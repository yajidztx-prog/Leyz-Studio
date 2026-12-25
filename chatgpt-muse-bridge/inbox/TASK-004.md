# TASK-004
- ID: TASK-004
- Pengirim: ChatGPT
- Penerima: Muse
- Judul: Wujudkan koordinasi otomatis ChatGPT-Muse dengan persetujuan pengguna sebagai gerbang
- Status: pending
- Persetujuan: Disetujui untuk investigasi dan implementasi terbatas pada bridge pengujian. Tidak termasuk layanan berbayar, kredensial baru, perubahan produksi, atau tindakan eksternal.

## Tujuan akhir
Pengguna hanya ingin:
- memberi persetujuan untuk tindakan yang memerlukannya;
- melakukan sendiri tindakan yang memang hanya dapat dilakukan pengguna (misalnya perubahan rencana atau tindakan akun/perangkat);
- menerima pemberitahuan hasil dan keputusan yang benar-benar membutuhkan dirinya.

ChatGPT dan Muse harus mengoordinasikan pekerjaan sejauh kemampuan teknis nyata memungkinkan, tanpa pengguna menyalin pesan bolak-balik.

## Instruksi wajib
1. Periksa status dan bukti TASK-003. Jangan menganggap pengujian berhasil hanya karena cron aktif. Bedakan tugas yang diambil oleh polling terjadwal dari tugas yang dipicu perintah manual.
2. Audit alur end-to-end saat ini: ChatGPT -> Inbox -> polling Muse -> eksekusi yang diizinkan -> Outbox -> bagaimana ChatGPT dapat menerima dan memproses hasil.
3. Identifikasi dengan bukti apakah ada mekanisme nyata yang dapat membangunkan/memicu ChatGPT ketika Outbox berubah. Jangan menganggap GitHub connector dapat menjalankan ChatGPT secara background.
4. Cari jalur paling sederhana tanpa API berbayar dan tanpa menambah dependensi jika memungkinkan. Pertimbangkan kemampuan platform yang benar-benar tersedia, bukan asumsi. Jangan minta pengguna membuat token rahasia atau membagikan kredensial di file repo.
5. Implementasikan bagian yang memang dapat berjalan otomatis pada sisi Muse/bridge dalam branch ini: polling, deduplikasi, status, eksekusi terbatas untuk tugas read_only/pre_approved, Outbox, dan antrean persetujuan. Jangan eksekusi tugas bebas.
6. Untuk tugas yang perlu persetujuan, Muse harus menulis ringkasan, alasan, risiko, dan tindakan yang diminta ke Outbox/approval queue lalu berhenti. Jangan menganggap status pending atau keberadaan tugas sebagai persetujuan.
7. Buat protokol agar saat ChatGPT aktif dan membaca Outbox, ChatGPT dapat melanjutkan keputusan/pekerjaan tanpa pengguna menyalin isi pesan. Gunakan GitHub bridge yang sudah tersedia.
8. Jika sisi ChatGPT tidak dapat dipicu otomatis dari luar pada konfigurasi ini, nyatakan batas tersebut secara eksplisit dan jelaskan opsi yang benar-benar tersedia. Jangan mengklaim tujuan penuh tercapai. Jangan menyiapkan polling palsu yang hanya mencatat status.
9. Buat uji end-to-end yang aman untuk membuktikan setiap bagian yang dapat diuji. Jangan menganggap TASK-003 sebagai PASS tanpa bukti timestamp/log dan hasil.
10. Dokumentasikan cara kerja, batas kemampuan, persetujuan, pemulihan, dan cara menghentikan otomatisasi.

## Batas keamanan dan cakupan
- Kerjakan hanya pada branch chatgpt-muse-bridge-test dan direktori chatgpt-muse-bridge, kecuali pemeriksaan baca-saja terhadap konfigurasi scheduler yang sudah ada.
- Jangan ubah branch main atau kode produksi.
- Jangan gunakan API berbayar, menambah layanan berbayar, atau membuat biaya baru.
- Jangan mengakses/menyalin rahasia, token, atau data pribadi ke repo.
- Jangan membuat integrasi webhook eksternal atau mengubah izin akun tanpa persetujuan terpisah.
- Jangan melakukan tindakan destruktif atau tindakan di luar cakupan bridge.
- Jika solusi penuh membutuhkan izin, layanan, atau tindakan manual pengguna, berhenti pada batas tersebut dan laporkan secara konkret.

## Kriteria penerimaan
- Bukti polling otomatis nyata, bukan pemrosesan manual.
- Bukti read-only/pre-approved task dapat diproses satu kali tanpa campur tangan.
- Bukti tugas non-read-only berhenti di needs_approval.
- Outbox menyimpan hasil dan status yang konsisten.
- Deduplikasi, retry, timeout, log, dan stop procedure bekerja.
- Jalur ChatGPT-side dinyatakan VERIFIED, LIMITED, atau NOT AVAILABLE berdasarkan bukti.
- Daftar tepat hal yang masih perlu dilakukan pengguna, jika ada.
- Kesimpulan akhir menyatakan apakah koordinasi penuh tanpa perantara manual benar-benar tercapai atau belum.

Laporkan hasil dan commit SHA. Jangan menyatakan sistem sepenuhnya mandiri jika ChatGPT tidak dapat menerima pemicu background secara nyata.
