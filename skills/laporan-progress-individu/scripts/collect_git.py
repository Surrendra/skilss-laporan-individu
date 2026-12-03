"""Read-only Git evidence collector. Python 3.9+, no external packages."""
import argparse
import datetime as dt
import json
from pathlib import Path
import re
import subprocess
from zoneinfo import ZoneInfo

DEFAULT_AUTHOR = 'zuren.dra96@gmail.com'


def git(path, *args, input_text=None):
    return subprocess.check_output(['git', '-C', str(path), *args], input=input_text,
                                   text=True, errors='replace', stderr=subprocess.PIPE)


def collect(config, base):
    year, month = map(int, config['month'].split('-'))
    zone = ZoneInfo(config.get('timezone', 'Asia/Makassar'))
    start = dt.datetime(year, month, 1, tzinfo=zone)
    end = dt.datetime(year + (month == 12), month % 12 + 1, 1, tzinfo=zone)
    emails = {e.strip().casefold() for e in config.get('author_emails', [DEFAULT_AUTHOR]) if e.strip()}
    if not emails:
        raise ValueError('author_emails wajib diisi')
    include_coauthors = config.get('include_coauthors', False)
    result = {'month': config['month'], 'timezone': str(zone), 'date_basis': 'author date',
              'author_emails': sorted(emails), 'include_coauthors': include_coauthors, 'repositories': []}
    for repo in config['repositories']:
        scope = repo.get('scope', 'ref' if 'ref' in repo else 'all_branches')
        entry = {'project': repo['project'], 'scope': scope, 'commits': [], 'changes': [],
                 'remote_freshness': 'Local snapshot only; no fetch performed.'}
        result['repositories'].append(entry)
        path = (base / repo['path']).resolve()
        entry['path'] = str(path)
        try:
            entry['shallow'] = git(path, 'rev-parse', '--is-shallow-repository').strip() == 'true'
            if scope == 'all_branches':
                refs = []
                for line in git(path, 'for-each-ref', '--format=%(refname)%09%(objectname)%09%(symref)',
                                'refs/heads/', 'refs/remotes/').splitlines():
                    name, tip, symbolic = line.split('\t')
                    if not symbolic:  # origin/HEAD is an alias, not an additional branch.
                        refs.append({'name': name, 'head': tip})
                # Include detached HEAD without changing the checked-out branch.
                head = git(path, 'rev-parse', '--verify', 'HEAD^{commit}').strip()
                entry['head'] = head
                if head not in {r['head'] for r in refs}:
                    refs.append({'name': 'HEAD', 'head': head})
            elif scope == 'ref':
                ref = repo.get('ref', 'HEAD')
                head = git(path, 'rev-parse', '--verify', ref + '^{commit}').strip()
                entry.update({'ref': ref, 'head': head})
                refs = [{'name': ref, 'head': head}]
            else:
                raise ValueError('scope harus all_branches atau ref')
            entry['refs'] = refs
            entry['limitations'] = ['Remote branches not fetched locally and deleted/unreachable branches are not covered.']
            if entry['shallow']:
                entry['limitations'].append('Shallow history may omit contributions within the selected month.')
            # Full ref traversal: commit-date filtering would miss rebased author dates.
            hashes = git(path, 'rev-list', '--stdin', input_text='\n'.join(sorted({r['head'] for r in refs}))).splitlines()
            for sha in hashes:
                parts = git(path, 'show', '-s', '--format=%H%x00%aI%x00%cI%x00%an%x00%ae%x00%B', sha).split('\0', 5)
                commit, authored, committed, name, email, message = parts
                date = dt.datetime.fromisoformat(authored).astimezone(zone)
                if not start <= date < end:
                    continue
                coauthors = re.findall(r'^Co-authored-by:.*?<([^<>]+)>\s*$', message, re.I | re.M)
                candidates = {email.casefold()}
                if include_coauthors:
                    candidates.update(e.casefold() for e in coauthors)
                matched = emails.intersection(candidates)
                if not matched:
                    continue
                parents = git(path, 'rev-list', '--parents', '-n', '1', sha).split()[1:]
                branches = []
                for ref in refs:
                    status = subprocess.run(['git', '-C', str(path), 'merge-base', '--is-ancestor', sha, ref['head']],
                                            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
                    if status.returncode == 0:
                        branches.append(ref['name'])
                    elif status.returncode != 1:
                        raise OSError('Unable to determine branch membership')
                patch_id = None
                if len(parents) <= 1:
                    patch = git(path, 'show', '--format=', '--binary', '--no-ext-diff', '--no-textconv', sha)
                    patch_result = git(path, 'patch-id', '--stable', input_text=patch).split()
                    if patch_result:
                        patch_id = patch_result[0]
                entry['commits'].append({'hash': commit, 'authored_at': authored, 'committed_at': committed,
                    'author': name, 'email': email, 'coauthor_emails': coauthors, 'merge': len(parents) > 1,
                    'branches': branches, 'patch_id': patch_id,
                    'message': message.strip(), 'files': git(path, 'diff-tree', '--root', '--no-commit-id', '--name-only', '-r', sha).splitlines()})
            entry['commits'].sort(key=lambda c: c['authored_at'])
            groups = {}
            for commit in entry['commits']:
                key = commit['patch_id'] or commit['hash']
                group = groups.setdefault(key, {'key': key, 'hashes': [], 'branches': set()})
                group['hashes'].append(commit['hash'])
                group['branches'].update(commit['branches'])
            entry['changes'] = [{**g, 'branches': sorted(g['branches'])} for g in groups.values()]
        except (subprocess.CalledProcessError, OSError) as exc:
            entry['error'] = str(exc)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('config', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    result = collect(json.loads(args.config.read_text()), args.config.resolve().parent)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2))
    if any('error' in r for r in result['repositories']):
        raise SystemExit(2)  # Partial results retained; never silently call this complete.
