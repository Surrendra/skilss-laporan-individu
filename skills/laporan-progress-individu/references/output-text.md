# Output teks ringkas

Gunakan jika pengguna memilih teks biasa, text, atau ringkasan Done dan TO DO NEXT. Tulis langsung di chat tanpa pengantar/penutup, tabel, header periode, blok kode, atau tautan file kecuali diminta. Jika pengguna meminta teks untuk disalin dalam blok kode atau file .txt, ikuti permintaan tersebut.

## Bentuk

```text
- Done

1. [Proyek A] Uraian singkat pekerjaan yang telah dilakukan
2. [Proyek B] Uraian singkat pekerjaan yang telah dilakukan [menunggu feedback setelah implementasi]

• TO DO NEXT

1. [Proyek A] Uraian pekerjaan lanjutan [sedang dikerjakan atau kendala yang diketahui]
2. [Proyek B] Rencana berikutnya yang dinyatakan secara eksplisit
```

Pertahankan label `- Done` dan `• TO DO NEXT` sesuai contoh pengguna. Nomor dimulai dari 1 pada setiap bagian, berurutan tanpa loncatan. Setiap item memakai `[Nama Proyek]`; gunakan alias proyek dari pengguna bila diberikan. Jangan mengambil nama proyek atau task dalam contoh sebagai data aktual.

## Redaksi dan pemetaan status

- Satu item adalah satu hasil/task yang ringkas, umumnya satu kalimat. Gabungkan commit dengan tujuan sama; hindari uraian teknis panjang dan paragraf laporan formal. Gunakan bahasa Indonesia natural. Pertahankan istilah, nama pihak, dan mention seperti `@guspurwania` hanya jika diberikan; jangan mengirim notifikasi atau pesan.
- **Done** memuat tindakan/hasil yang telah dilakukan dan terbukti. Jika implementasi selesai tetapi menunggu feedback/UAT, tulis hasilnya beserta ketergantungan secara jelas, misalnya “Implementasi ekspor Excel selesai [menunggu feedback]” hanya jika penyelesaiannya memang didukung sumber.
- “Menunggu feedback Excel” saja tidak membuktikan implementasi selesai. Jangan mengubahnya menjadi klaim selesai. Jika status tersebut diberikan secara eksplisit di bagian Done oleh pengguna, pertahankan pengelompokannya dan redaksi status terbatas itu; jika belum dikelompokkan, letakkan tindak lanjut menunggu/mengecek feedback di TO DO NEXT. Klarifikasi hanya jika status ambigu memengaruhi kesimpulan penting.
- **TO DO NEXT** mencakup task yang sedang dikerjakan, kendala yang belum terselesaikan, ketergantungan yang perlu ditindaklanjuti, dan rencana eksplisit. Gunakan keterangan dalam kurung siku untuk status, blocker atau koordinasi jika tersedia.
- Jangan mencantumkan seluruh task yang sama di kedua bagian. Bila perlu membedakan hasil dan tindak lanjut, tulis tindakan yang berbeda, misalnya Done: implementasi pratinjau; TO DO NEXT: tindak lanjut UAT yang memang tercatat.
- Konteks hasil rapat dipadatkan tanpa menghilangkan makna, misalnya “Mengembangkan pratinjau TTE massal untuk kebutuhan SKPP dan slip gaji hasil rapat BPKAD”; status pengembangan tetap sesuai bukti.
- Jangan mengarang rencana, tanggal, manfaat terukur, klaim deployment, atau status selesai. Filter author dan bulan tetap berlaku bila bersumber dari Git.
- Bila suatu bagian kosong, tulis “Belum ada data terverifikasi.” di bawah label, tanpa membuat task palsu. Jika ketidaklengkapan bukti material, sisipkan keterangan singkat pada item terkait atau pada bagian kosong, misalnya “[cakupan remote berdasarkan snapshot lokal]”; jangan membuat bagian ketiga hanya untuk catatan.

Simpan keterlacakan sumber secara internal atau dalam evidence pendamping jika workflow sudah menghasilkannya. Jangan tampilkan hash panjang dan catatan proses pada teks ringkas kecuali diminta. Mode teks saja tidak mewajibkan pembuatan report.json, evidence.json atau file output bila hanya merapikan catatan pengguna.

## Contoh prompt

“Gunakan $laporan-progress-individu untuk laporan November 2026 dari repository yang saya berikan. Output hanya teks biasa dengan bagian Done dan TO DO NEXT. Setiap item memakai [Nama Proyek], satu kalimat ringkas. Author zuren.dra96@gmail.com; periksa semua branch lokal dan remote-tracking yang tersedia.”

Untuk catatan manual: “Gunakan $laporan-progress-individu untuk merapikan catatan berikut menjadi teks Done dan TO DO NEXT saja. Pertahankan status dan mention yang diberikan. Tidak perlu analisis repository.”
