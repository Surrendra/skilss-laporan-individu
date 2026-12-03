# Konfigurasi dan penggunaan

## Pilihan format output

Tentukan lewat prompt atau field `output_format`: `docx` (default), `text`, atau `both`. Agen memilih alur; `build_docx.py` khusus Word dan tidak membaca field ini untuk mengubah format. Untuk teks saja, gunakan `output-text.md` dan tampilkan langsung di chat; tidak perlu memanggil builder, menyalin aset, atau membuat file. Untuk keduanya, sintesis bukti sekali lalu gunakan hasil/status yang sama. `.txt` dibuat hanya bila diminta.

Contoh prompt: “Output hanya teks biasa, format Done dan TO DO NEXT, setiap item diberi [Nama Proyek].” Word tetap tersedia lewat “Output .docx”, atau pilih “Output Word dan ringkasan teks”.

Collector menggunakan Python 3.9+ (zoneinfo dan Git). Builder memerlukan python-docx. Gunakan runtime Documents bila tersedia.

Contoh config.json, path relatif terhadap file konfigurasi:

```json
{
  "month": "2026-10",
  "timezone": "Asia/Makassar",
  "author_emails": ["zuren.dra96@gmail.com"],
  "include_coauthors": false,
  "repositories": [
    {"project": "Kantor Virtual", "path": "/path/repo-kantor-virtual"},
    {"project": "Sistem Notifikasi", "path": "/path/repo-notifikasi"}
  ]
}
```

Jalankan `python scripts/collect_git.py config.json evidence.json`. Exit code 2 berarti ada repo gagal; hasil parsial disimpan. Default email adalah zuren.dra96@gmail.com jika author_emails tidak diberikan. Email difilter berdasarkan author, bukan committer; co-author dapat disertakan dengan include_coauthors: true bila diminta. Collector tidak melakukan fetch dan tidak menilai status hasil kerja.

Setelah agen memeriksa bukti dan menyusun narasi, contoh struktur report.json:

```json
{
  "month": "2026-10",
  "projects": [
    {
      "name": "Nama Proyek",
      "done": [{"title": "Judul hasil kerja", "paragraphs": ["Uraian tujuan, perubahan, dan hasil yang didukung bukti."]}],
      "ongoing": [],
      "planned": []
    }
  ],
  "innovations": ["Usulan inovasi (usulan AI, belum diajukan): ..."],
  "attachments": []
}
```

Opsional: `profile` untuk override field assets/profile.json; `sign_date` berupa tanggal yang diberikan pengguna; `letterhead`/`photo` path gambar pengganti; `attachments` berisi `{ "title": "Nama kegiatan", "images": [{"label": "Step 1", "path": "gambar.png"}] }`. Maksimal tiga gambar per tabel; pisahkan menjadi lampiran berikutnya bila lebih banyak. Gambar tinggi/lebar ekstrem perlu disesuaikan setelah render.

Profil default berasal dari contoh, termasuk nama pejabat; periksa relevansi sebelum menerbitkan. Report JSON adalah isi kurasi, bukan hasil collector otomatis. Pemetaan bukti disimpan terpisah agar hash panjang tidak mengubah format laporan.

## Input latar belakang task

Konteks dapat diberikan langsung di prompt atau file JSON pendamping dengan `task_contexts`. Contoh hipotetis:

```json
{
  "task_contexts": [
    {
      "task_id": "kv-preview-tte-massal",
      "project": "Kantor Virtual",
      "task_title": "Pratinjau dokumen TTE massal",
      "background": "Rapat dengan OPD terkait membahas kebutuhan pemeriksaan dokumen TTE massal.",
      "requirement": "Menyediakan pratinjau dokumen bagi verifikator.",
      "expected_benefit": "Mempermudah verifikator memverifikasi dokumen.",
      "source": {"type": "user_note", "description": "Catatan hasil rapat yang diberikan pengguna"}
    }
  ]
}
```

`event_date`, `stakeholders` dan `implementation_refs` boleh ditambahkan jika diketahui. Jangan mengisi placeholder sebagai fakta. Agen memadankan konteks dengan task, memeriksa bukti implementasi, lalu menulis narasi ke `paragraphs` item laporan. Item boleh menyimpan `task_id` dan `context` sebagai metadata; builder tidak merender metadata atau merangkai narasi otomatis. Collector Git tidak membaca kebutuhan rapat; konteks ini diolah agen pada tahap sintesis. Baca `task-context.md` untuk aturan atribusi dan contoh redaksi berdasarkan status.

Contoh tambahan prompt:

```text
Konteks task proyek Kantor Virtual — Pratinjau dokumen TTE massal:
Berdasarkan hasil rapat dengan OPD terkait, dibutuhkan pratinjau dokumen
agar verifikator lebih mudah memverifikasi dokumen.
Gunakan konteks ini sebagai latar belakang narasi task tersebut.
Tentukan hasil implementasi dan statusnya dari bukti repository;
jangan menganggap kebutuhan rapat sebagai bukti fitur sudah selesai.
```

Contoh prompt: “Gunakan $laporan-progress-individu untuk laporan Oktober 2026. Repo: /path/repo-a dan /path/repo-b. Email Git saya: nama@example.com. Hasilkan DOCX dan catatan bukti.”

## Blok tiga gambar penandatangan

Default `signatures_mode` adalah `reference_images`, memakai tabel asli dari `assets/reference-word.docx`. Ketiga gambar ikut disematkan ke DOCX, bukan ditautkan ke path eksternal. Urutan dan ukuran mengikuti Word contoh. `sign_date` mengganti tanggal contoh dan tidak diambil otomatis dari periode laporan. Tanpa nilai, placeholder tanggal dipertahankan.

Opsional: `signature_reference` adalah path DOCX alternatif relatif terhadap JSON, dengan satu tabel yang memuat teks Tertanda, dan Mengetahui, serta tepat tiga gambar. `signatures_mode: "blank"` menghasilkan nama/jabatan dan ruang kosong. Gunakan mode kosong atau referensi baru jika profil penandatangan berbeda; gambar default masih memuat identitas asli contoh dan tidak dapat mengikuti override profil secara otomatis.

## Lampiran screenshot setelah penandatangan

Contoh report.json (tambahkan pada struktur laporan di atas):

```json
{
  "include_attachments_section": true,
  "attachments": [
    {
      "title": "Bukti pengembangan form pengajuan",
      "project": "Kantor Virtual",
      "activity": "1.1.a. Pengembangan form pengajuan",
      "description": "Tampilan hasil implementasi form.",
      "images": [
        {
          "label": "Form pengajuan",
          "path": "screenshots/form-pengajuan.png",
          "caption": "Kolom unggah dokumen dan informasi pengajuan terlihat pada halaman form.",
          "captured_at": "3 Desember 2026",
          "source": "http://localhost:8000/pengajuan",
          "environment": "Lokal; kondisi saat pengambilan, bukan bukti deployment November"
        }
      ]
    }
  ]
}
```

`title` dan `images` wajib untuk setiap lampiran; `label` dan `path` wajib untuk tiap gambar. Field lain opsional. Path relatif terhadap file report.json. Sumber jangan memuat token atau parameter rahasia. Satu lampiran maksimal tiga gambar; gunakan satu gambar per lampiran untuk screenshot desktop agar teks terbaca. Tanggal/sumber hanya diisi jika diketahui; jangan menebak.

Prompt tambahan: “Sertakan lampiran screenshot setelah penandatangan. Screenshot ada di /path/bukti-progress. Kelompokkan berdasarkan proyek/kegiatan, beri caption dan catat asal bukti. Bila screenshot belum tersedia, tandai keterbatasannya.”

Untuk pengambilan langsung: “Ambil screenshot bukti dari aplikasi lokal yang sudah berjalan di http://localhost:8000, lalu lampirkan setelah penandatangan. Gunakan data contoh dan catat tanggal pengambilan.” Akses aplikasi/browser tetap bergantung pada alat dan login yang tersedia.

## Cakupan semua branch

Tanpa `ref`, default setiap repo adalah `scope: "all_branches"`: semua branch lokal, remote-tracking yang sudah tersedia lokal, dan detached HEAD bila ada. Tags, stash, reflog dan commit yang tidak terjangkau dari branch/HEAD tidak termasuk. Tidak ada checkout atau fetch otomatis. Daftar `refs` beserta tip hash dan `branches` pada tiap commit dicatat dalam evidence.json. Keanggotaan branch adalah kondisi saat pengambilan, bukan rekonstruksi branch historis.

`commits` berisi hash unik dalam bulan yang cocok dengan author; `changes` mengelompokkan stable patch-id identik untuk sintesis tanpa menggandakan cherry-pick/rebase. Semua hash sumber tetap tersimpan. Merge/commit kosong tanpa patch-id tidak dipaksakan bergabung. Grouping hanya di dalam repository; untuk fork lintas repository, agen memeriksa kesetaraan bukti sebelum menggabungkan narasi.

Untuk membatasi satu ref atas permintaan pengguna: `{ "project": "Nama", "path": "/path/repo", "scope": "ref", "ref": "main" }`. Konfigurasi lama yang memiliki `ref` saja tetap dibaca sebagai mode satu ref. Untuk seluruh branch, hilangkan `ref` atau set `scope: "all_branches"`.

Prompt: “Gunakan $laporan-progress-individu untuk laporan November 2026, semua branch lokal dan remote-tracking yang tersedia, author zuren.dra96@gmail.com. Catat keterbatasan snapshot remote dan hindari duplikasi perubahan antarbranch.”
