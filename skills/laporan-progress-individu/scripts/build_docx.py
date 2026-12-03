"""Generate editable monthly report from curated JSON; requires python-docx."""
import argparse
import json
from copy import deepcopy
from io import BytesIO
from pathlib import Path
from docx import Document
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.image.image import Image

ROOT = Path(__file__).resolve().parents[1]
MONTHS = ['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember']


def add_reference_signers(doc, reference, place, sign_date):
    """Reuse the native signature table and its three unchanged image blobs."""
    source = Document(reference)
    candidates = [t for t in source.tables
                  if 'Tertanda,' in t._element.xpath('.//w:t/text()')
                  and 'Mengetahui,' in t._element.xpath('.//w:t/text()')
                  and len(t._element.xpath('.//a:blip')) == 3]
    if len(candidates) != 1:
        raise ValueError('Referensi harus memiliki tepat satu tabel penandatangan dengan tiga gambar')
    table = deepcopy(candidates[0]._element)
    for style in table.xpath('./w:tblPr/w:tblStyle'):
        # Import the table style as well as direct formatting.
        style_id = style.get(qn('w:val'))
        if not doc.styles.element.xpath(f'./w:style[@w:styleId="{style_id}"]'):
            original = source.styles.element.xpath(f'./w:style[@w:styleId="{style_id}"]')
            if original:
                doc.styles.element.append(deepcopy(original[0]))
    for blip in table.xpath('.//a:blip'):
        old_id = blip.get(qn('r:embed'))
        image = source.part.rels[old_id].target_part.blob
        new_id, _ = doc.part.get_or_add_image(BytesIO(image))
        blip.set(qn('r:embed'), new_id)
    # Word drawing IDs must be unique in the destination document.
    next_id = max([int(n.get('id')) for n in doc.element.xpath('.//wp:docPr')] or [0]) + 1
    for drawing in table.xpath('.//wp:docPr'):
        drawing.set('id', str(next_id))
        next_id += 1
    texts = table.xpath('.//w:t')
    date_nodes = [t for t in texts if t.text and t.text.startswith('Bali,')]
    if len(date_nodes) != 1:
        raise ValueError('Tanggal penandatangan pada referensi tidak ditemukan secara unik')
    date_nodes[0].text = f'{place}, {sign_date}'
    # Remove historical change records, retaining the current table structure.
    for change in table.xpath('.//w:tblGridChange'):
        change.getparent().remove(change)
    for p in table.xpath('.//w:p')[:-1]:
        ppr = p.get_or_add_pPr()
        keep = OxmlElement('w:keepNext')
        ppr.append(keep)
    for flag in table.xpath('.//w:cantSplit'):
        flag.set(qn('w:val'), '1')
    doc.element.body.insert(len(doc.element.body) - 1, table)


def build(data, base, output):
    profile = json.loads((ROOT / 'assets/profile.json').read_text())
    profile.update(data.get('profile', {}))
    year, month = map(int, data['month'].split('-'))
    if not 1 <= month <= 12:
        raise ValueError('Invalid month')
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.top_margin = sec.bottom_margin = Cm(2)
    sec.left_margin = sec.right_margin = Cm(2.5)
    normal = doc.styles['Normal']
    normal.font.name, normal.font.size = 'Arial', Pt(12)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(0)

    def asset(key, default):
        return (base / data[key]).resolve() if key in data else ROOT / 'assets' / default

    def paragraph(text='', bold=False, center=False, indent=0, first=0, keep=False, italic=False):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Cm(indent)
        p.paragraph_format.first_line_indent = Cm(first)
        p.paragraph_format.keep_with_next = keep
        p.paragraph_format.widow_control = True
        run = p.add_run(text)
        run.bold, run.italic = bold, italic
        return p

    p = paragraph(center=True)
    p.add_run().add_picture(str(asset('letterhead', 'letterhead.png')), width=Cm(16))
    paragraph('LAPORAN', True, True)
    paragraph(f'PROGRESS INDIVIDUAL {MONTHS[month-1]} {year}', True, True)
    paragraph()
    paragraph(profile['mission_intro'], True, True)
    paragraph(profile['mission'], True, True, italic=True)
    paragraph()
    table = doc.add_table(rows=3, cols=3)
    table.style = 'Table Grid'
    table.autofit = False
    for col, width in zip(table.columns, [4, 3.2, 8.8]):
        col.width = Cm(width)
    for row in table.rows:
        for cell, width in zip(row.cells, [4, 3.2, 8.8]):
            cell.width = Cm(width)
    photo = table.cell(0, 0).merge(table.cell(2, 0))
    photo.paragraphs[0].add_run().add_picture(str(asset('photo', 'photo.png')), width=Cm(3.4))
    for index, (label, key) in enumerate([('Nama','name'),('NIP','nip'),('Jabatan','position')]):
        table.cell(index, 1).paragraphs[0].add_run(label).bold = True
        table.cell(index, 2).text = profile[key]
    paragraph()
    for number, project in enumerate(data['projects'], 1):
        paragraph(f"{number}. {project['name']}", True, keep=True)
        for status, key, title in [(1,'done','Sudah Dikerjakan'),(2,'ongoing','Sedang Dikerjakan'),(3,'planned','Akan Dikerjakan')]:
            paragraph(f'{number}.{status}. {title}', True, indent=.45, keep=True)
            items = project.get(key, [])
            if not items:
                paragraph('Belum ada data terverifikasi untuk bagian ini.', indent=1.45)
            for i, item in enumerate(items):
                # Label supports more than 26 activities.
                n, label = i + 1, ''
                while n:
                    n, rem = divmod(n - 1, 26)
                    label = chr(97 + rem) + label
                paragraph(f"{label}. {item['title']}", True, indent=.8, keep=True)
                for text in item.get('paragraphs', []):
                    paragraph(text, indent=1.45, first=1.25)
    paragraph('Saran Inovasi', True, keep=True)
    for text in data.get('innovations') or ['Belum ada data saran inovasi yang terverifikasi.']:
        paragraph(text, indent=.8)
    doc.add_page_break()
    mode = data.get('signatures_mode', 'reference_images')
    if mode == 'reference_images':
        add_reference_signers(doc, asset('signature_reference', 'reference-word.docx'),
                              profile['place'], data.get('sign_date', '[tanggal penandatanganan]'))
    elif mode == 'blank':
        p = paragraph(f"{profile['place']}, {data.get('sign_date', '[tanggal penandatanganan]')}\nTertanda,")
        p.paragraph_format.left_indent = Cm(8)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.keep_with_next = True
        p = paragraph(profile['name'] + '\n' + profile['position'] + '\nNIP. ' + profile['nip'])
        p.paragraph_format.left_indent = Cm(8)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(50)
        paragraph('Mengetahui,', center=True, keep=True)
        supervisors = profile.get('supervisors', [])
        if supervisors:
            table = doc.add_table(rows=1, cols=len(supervisors))
            for cell, signer in zip(table.rows[0].cells, supervisors):
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.add_run(signer['position'])
                p = cell.add_paragraph()
                p.paragraph_format.space_before = Pt(50)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.add_run(signer['name'] + '\nNIP. ' + signer['nip'])
    else:
        raise ValueError('signatures_mode harus reference_images atau blank')
    for attachment_number, attachment in enumerate(data.get('attachments', []), 1):
        doc.add_page_break()
        paragraph('Lampiran', True, keep=True)
        paragraph(f"{attachment_number}. {attachment['title']}", True, keep=True)
        for key, label in [('project', 'Proyek'), ('activity', 'Kegiatan'), ('description', 'Keterangan')]:
            if attachment.get(key):
                paragraph(f'{label}: {attachment[key]}', keep=True)
        images = attachment['images']
        if not 1 <= len(images) <= 3:
            raise ValueError('Setiap lampiran memuat 1 sampai 3 gambar')
        table = doc.add_table(rows=2, cols=len(images))
        table.style = 'Table Grid'
        table.autofit = False
        for column in table.columns:
            column.width = Cm(16 / len(images))
        for i, im in enumerate(images):
            table.cell(0, i).text = im['label']
            cell = table.cell(1, i)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1
            path = (base / im['path']).resolve()
            source = Image.from_file(str(path))
            # Bound height as well as width so tall captures stay on the page.
            width = min(int(Cm(15 / len(images))), int(Cm(12) * source.px_width / source.px_height))
            p.add_run().add_picture(str(path), width=width)
            for key, label in [('caption', ''), ('captured_at', 'Diambil'), ('source', 'Sumber'), ('environment', 'Lingkungan')]:
                if im.get(key):
                    p = cell.add_paragraph()
                    p.paragraph_format.line_spacing = 1
                    p.paragraph_format.space_after = Pt(3)
                    p.add_run((label + ': ' if label else '') + im[key]).font.size = Pt(10)
    if not data.get('attachments') and data.get('include_attachments_section', False):
        doc.add_page_break()
        paragraph('Lampiran', True, keep=True)
        paragraph('Belum ada screenshot bukti progres yang tersedia dan terverifikasi.')
    # Prevent signature/image rows from splitting across pages.
    for table in doc.tables:
        for row in table.rows:
            row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    doc.core_properties.title = f'Laporan Progress Individual {MONTHS[month-1]} {year}'
    doc.core_properties.author = profile['name']
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    build(json.loads(args.report.read_text()), args.report.resolve().parent, args.output)
