# Prompt Laporan Progress Individu

Skill `$laporan-progress-individu` merangkum kontribusi pribadi lintas repository dengan pilihan output Word (`.docx`), teks **Done / TO DO NEXT**, atau keduanya.

Default analisis menggunakan author `zuren.dra96@gmail.com`, zona waktu `Asia/Makassar`, serta seluruh branch lokal dan remote-tracking yang sudah tersedia di repository. Tidak ada fetch otomatis; branch remote yang belum tersedia lokal tidak ikut terbaca. Commit lintas branch dideduplikasi dan perubahan cherry-pick identik dikelompokkan.

## Mulai menggunakan

Skill personal pada komputer ini terpasang di `/Users/surendramadeoffice/.codex/skills/laporan-progress-individu`. Source yang dapat dipelihara tersedia di [skills/laporan-progress-individu/SKILL.md](skills/laporan-progress-individu/SKILL.md).

Untuk penggunaan lewat terminal:

```bash
cd /Users/surendramadeoffice/AI-Project/skill-progress-individu
codex
```

Paste salah satu prompt berikut ke percakapan Codex. Ganti bulan, path dokumen, lokasi screenshot, atau konteks task sesuai kebutuhan. Jika memakai source dari repository ini tanpa skill personal terpasang, sertakan path `skills/laporan-progress-individu/SKILL.md` dan minta Codex membacanya.

## 1. Membuat laporan Word

```text
Gunakan $laporan-progress-individu untuk membuat laporan November 2026.

Repository:
- /Users/surendramadeoffice/Docker/kanal-virtual-11/E-Office
- /Users/surendramadeoffice/Docker/bmc/web_crisis_center
- /Users/surendramadeoffice/Docker/notifikasi/notif

Author: zuren.dra96@gmail.com
Zona waktu: Asia/Makassar.
Periksa semua branch lokal dan remote-tracking yang tersedia,
bukan hanya branch aktif. Jangan melakukan fetch otomatis.
Hindari duplikasi commit dan perubahan cherry-pick.

Buat laporan .docx mengikuti referensi pada skill,
termasuk tiga gambar penandatangan dari reference-word.docx.
Jika tanggal penandatanganan belum diberikan, gunakan kolom isian tanggal.

Simpan di:
/Users/surendramadeoffice/AI-Project/skill-progress-individu/output/

Sertakan catatan bukti, branch yang dianalisis, dan keterbatasan datanya.
```

Word berisi progres per proyek dengan bagian Sudah Dikerjakan, Sedang Dikerjakan, dan Akan Dikerjakan. Gambar penandatangan merupakan elemen visual template; penyalinannya tidak membuat tanda tangan digital baru.

## 2. Output hanya teks Done dan TO DO NEXT

```text
Gunakan $laporan-progress-individu untuk merangkum progres November 2026.

Repository:
- /Users/surendramadeoffice/Docker/gdas/
- /Users/surendramadeoffice/Docker/gdas/balizoo
- /Users/surendramadeoffice/Docker/calonpolisi-api
- /Users/surendramadeoffice/Docker/sso-bali-zoo

Author: zuren.dra96@gmail.com
Zona waktu: Asia/Makassar.
Periksa semua branch lokal dan remote-tracking yang tersedia.
Hindari duplikasi commit dan perubahan cherry-pick.

Output hanya teks biasa langsung di chat, tanpa membuat Word.
Gunakan tepat dua bagian:
- Done
• TO DO NEXT

Gunakan daftar bernomor mulai dari 1 pada setiap bagian.
Awali setiap task dengan [Nama Proyek].
Buat ringkas, satu kalimat per task, dan pertahankan status/kendalanya.
Pekerjaan yang masih berjalan dan rencana eksplisit masuk TO DO NEXT.
Jangan menganggap task selesai hanya karena ada commit.
```

Contoh bentuk output, bukan data capaian sebenarnya:

```text
- Done

1. [Proyek A] Memperbaiki tampilan daftar dokumen
2. [Proyek B] Menyelesaikan implementasi ekspor Excel [menunggu feedback]

• TO DO NEXT

1. [Proyek A] Melanjutkan penyesuaian pemetaan kode [sedang koordinasi dengan accounting]
```

## 3. Word dan ringkasan teks sekaligus

Gunakan prompt nomor 1, lalu ganti instruksi output dengan:

```text
Hasilkan keduanya:
1. Laporan .docx sesuai referensi skill, disimpan di folder output.
2. Ringkasan teks langsung di chat dengan bagian Done dan TO DO NEXT.

Gunakan hasil analisis yang sama agar status task konsisten.
Setiap item ringkasan memakai [Nama Proyek] dan satu kalimat singkat.
```

## 4. Memperbarui laporan lama dengan analisis ulang

```text
Gunakan $laporan-progress-individu versi terbaru untuk memperbarui
laporan November 2026 berikut:
/path/laporan-yang-sudah-dibuat.docx

Analisis ulang semua branch lokal dan remote-tracking yang tersedia pada:
- /Users/surendramadeoffice/Docker/kanal-virtual-11/E-Office
- /Users/surendramadeoffice/Docker/bmc/web_crisis_center
- /Users/surendramadeoffice/Docker/notifikasi/notif

Author: zuren.dra96@gmail.com
Periode: 1–30 November 2026, zona waktu Asia/Makassar.
Jangan melakukan fetch otomatis.
Hindari duplikasi commit dan perubahan cherry-pick.

Perbarui isi berdasarkan bukti terbaru. Pertahankan catatan manual
dan latar belakang task yang masih relevan. Tandai konflik atau
informasi yang belum dapat diverifikasi.

Gunakan tiga gambar penandatangan dari reference-word.docx pada skill.
Pertahankan tanggal penandatanganan yang sudah ada.
Pertahankan lampiran screenshot yang relevan setelah penandatangan.

Simpan file baru dengan akhiran -revisi.docx di folder yang sama.
Jangan menimpa dokumen asli.
Sertakan ringkasan perubahan dan keterbatasan bukti.
```

Dokumen lama tidak otomatis berubah ketika skill diperbarui; jalankan permintaan revisi seperti di atas.

## 5. Revisi penandatangan saja

```text
Gunakan $laporan-progress-individu untuk memperbarui dokumen:
/path/laporan-yang-sudah-dibuat.docx

Ganti hanya bagian penandatangan dengan tiga gambar dan susunan tabel
dari reference-word.docx pada skill.
Pertahankan isi laporan, tanggal, dan lampiran yang sudah ada.
Tidak perlu menganalisis ulang repository.

Simpan file baru dengan akhiran -revisi-penandatangan.docx.
Jangan menimpa dokumen asli.
```

## 6. Menambahkan latar belakang task

Tambahkan konteks berikut pada prompt pembuatan atau revisi laporan. Isi contoh harus sesuai fakta yang Anda ketahui:

```text
Latar belakang task:
- Proyek: Kantor Virtual
- Task: Pengelolaan dokumen TTE massal untuk SKPP dan slip gaji
- Konteks: Hasil rapat bersama BPKAD menyimpulkan kebutuhan
  penambahan dan pratinjau dokumen pada pengajuan TTE massal
  untuk mendukung pemeriksaan dokumen SKPP dan slip gaji.
- Tujuan: Mempermudah verifikator memeriksa kelengkapan dokumen.

Gunakan konteks ini sebagai dasar redaksi task yang sesuai.
Susun narasi dari latar belakang, tindak lanjut, hasil/status,
dan manfaat yang dituju.
Tentukan implementasi dan status berdasarkan bukti repository.
Jangan menganggap keputusan rapat sebagai bukti fitur sudah selesai.
Jangan menebak tanggal rapat atau hasil pengujian.
```

Konteks dapat berbeda untuk setiap task. Cantumkan nama proyek dan task agar konteks tidak diterapkan ke kegiatan lain. Catatan langsung cukup; file notulen dapat dilampirkan jika tersedia.

Untuk teks ringkas, tambahkan:

```text
Padatkan latar belakang menjadi frasa singkat yang relevan pada item task.
Pertahankan format Done dan TO DO NEXT tanpa paragraf panjang.
```

## 7. Lampiran screenshot dari folder

Tambahkan pada prompt Word:

```text
Sertakan Lampiran setelah bagian penandatangan, pada halaman baru.
Screenshot tersedia di:
/path/folder-screenshot

Kelompokkan berdasarkan proyek dan kegiatan.
Beri nomor lampiran, judul, caption, serta sumber dan tanggal
pengambilan jika diketahui. Hubungkan gambar dengan task terkait.
Pastikan gambar terbaca dan tidak terpotong.

Jangan memakai screenshot contoh sebagai bukti bulan baru.
Jika bukti belum tersedia, tulis keterangan belum tersedia.
Jangan membuat screenshot fiktif.
```

Untuk menambah screenshot ke laporan lama tanpa analisis ulang:

```text
Gunakan $laporan-progress-individu untuk menambahkan lampiran screenshot
ke /path/laporan-yang-sudah-dibuat.docx.

Gambar ada di /path/folder-screenshot.
Letakkan setelah bagian penandatangan dan kaitkan dengan task yang sesuai.
Pertahankan isi laporan serta tanggal. Tidak perlu analisis ulang Git.
Simpan file baru dengan akhiran -revisi-lampiran.docx.
```

## 8. Mengambil screenshot dari aplikasi yang berjalan

```text
Ambil screenshot bukti progres dari aplikasi lokal yang sudah berjalan:
http://localhost:8000

Task yang perlu didokumentasikan:
- [Nama Proyek] Nama fitur dan halaman yang relevan

Gunakan data contoh. Hindari menampilkan token atau data pribadi.
Catat tanggal pengambilan, halaman sumber, dan lingkungan aplikasi.
Lampirkan setelah bagian penandatangan pada laporan Word.
Jangan mengubah data aplikasi untuk membuat bukti terlihat berhasil.
Jika akses atau login belum tersedia, sampaikan keterbatasannya.
```

Pengambilan langsung bergantung pada alat browser dan akses aplikasi yang tersedia. Screenshot kondisi sekarang tidak otomatis membuktikan kondisi aplikasi pada bulan laporan; skill akan memberi keterangan bila periodenya berbeda.

## 9. Merapikan catatan manual menjadi teks

```text
Gunakan $laporan-progress-individu untuk merapikan catatan berikut.
Output hanya teks biasa dengan bagian Done dan TO DO NEXT.
Gunakan daftar bernomor dan label [Nama Proyek].
Pertahankan status, kendala, dan mention yang saya berikan.
Tidak perlu mengakses repository atau membuat Word.

Catatan:
[Tempel catatan pekerjaan di sini]
```

## Memilih prompt

| Kebutuhan | Pilihan |
| --- | --- |
| Laporan formal bulanan | Prompt 1 |
| Update ringkas untuk disalin | Prompt 2 |
| Laporan formal dan ringkasan | Prompt 3 |
| Melengkapi capaian dari semua branch pada laporan lama | Prompt 4 |
| Mengganti penandatangan saja | Prompt 5 |
| Menambahkan alasan/kebutuhan suatu task | Tambahan pada prompt 6 |
| Menampilkan bukti screenshot | Tambahan pada prompt 7 atau 8 |
| Merapikan catatan yang sudah ditulis | Prompt 9 |

Paket skill tersedia di [output/laporan-progress-individu.zip](output/laporan-progress-individu.zip). Perubahan pada source repository perlu disinkronkan ke skill personal agar pemakaian berikutnya menggunakan versi yang sama.

## 1. REPOSITORY

# PEMPROV BALI
- /Users/surendramadeoffice/Docker/kanal-virtual-11/E-Office
- /Users/surendramadeoffice/Docker/bmc/web_crisis_center
- /Users/surendramadeoffice/Docker/notifikasi/notif

# MEDIA CERIA
- /Users/surendramadeoffice/Docker/gdas/
- /Users/surendramadeoffice/Docker/gdas/balizoo
- /Users/surendramadeoffice/Docker/calonpolisi-api
- /Users/surendramadeoffice/Docker/sso-bali-zoo
