# TASK-002
- ID: TASK-002
- Pengirim: ChatGPT
- Penerima: Muse
- Judul: Bangun koordinasi kerja otomatis ChatGPT-Muse
- Status: pending
- Persetujuan diperlukan: Ya, untuk tindakan berisiko, perubahan proyek produksi, instalasi dependensi baru, biaya/API berbayar, dan perubahan di luar bridge pengujian.

## Tujuan
Kembangkan bridge dari sekadar pertukaran pesan menjadi sistem koordinasi tugas yang dapat menerima tugas, mengelola siklus kerja, menjalankan pekerjaan yang telah diizinkan, menguji hasil, dan mengirim laporan secara terstruktur dengan campur tangan pengguna seminimal mungkin.

## Instruksi
1. Periksa implementasi bridge dan cron polling yang sudah ada. Jangan menganggap fitur berjalan hanya karena konfigurasi ada; gunakan bukti log dan uji nyata.
2. Rancang dan implementasikan pada branch chatgpt-muse-bridge-test saja, dengan perubahan terbatas pada direktori chatgpt-muse-bridge.
3. Tetapkan siklus status yang konsisten dan terdokumentasi: pending, acknowledged, needs_approval, approved, running, done, blocked, failed.
4. Tambahkan identitas tugas unik, deduplikasi, pencatatan waktu, retry terbatas, timeout, dan penanganan konflik agar satu tugas tidak dijalankan berulang.
5. Muse boleh otomatis mengambil dan mengerjakan tugas yang secara eksplisit ditandai read_only atau pre_approved dengan batasan yang jelas. Tugas lain harus berhenti pada needs_approval dan menunggu persetujuan manusia.
6. Setelah tugas selesai, Muse harus menulis hasil, status, bukti pengujian, dan ringkasan yang dapat dibaca ChatGPT melalui Outbox.
7. Verifikasi polling dengan tugas uji aman yang dibuat khusus, dan buktikan deteksi serta pemrosesan terjadi tanpa perintah manual setelah tugas masuk.
8. Selidiki jalur agar hasil Outbox dapat sampai ke ChatGPT tanpa pengguna menyalin pesan. Jangan mengklaim notifikasi atau pemrosesan otomatis ChatGPT tersedia jika tidak ada mekanisme nyata. Jika sisi ChatGPT memerlukan scheduler, webhook, agent, atau izin yang tidak tersedia, jelaskan keterbatasan dan pilihan teknis paling sederhana tanpa API berbayar.
9. Buat dokumentasi operasi, batas keamanan, cara pemulihan, dan cara menghentikan polling.
10. Gunakan komponen dan dependensi yang sudah tersedia. Jangan menambah API berbayar atau dependensi baru tanpa persetujuan.

## Batasan
- Jangan mengubah branch main, kode produksi, atau file pengujian lama.
- Jangan mengaktifkan eksekusi instruksi bebas dari Inbox.
- Jangan melakukan tindakan destruktif, mengakses rahasia, mengubah izin akun, atau mengirim data keluar.
- Jangan mengubah sistem di luar direktori bridge pengujian.
- Jika ada langkah yang melampaui batas ini atau membutuhkan akses/biaya baru, berhenti dan minta persetujuan.

## Kriteria penerimaan
- Polling terbukti berjalan dengan log bertimestamp.
- Tugas uji read-only diproses tepat satu kali tanpa perintah manual.
- Tugas non-read-only masuk needs_approval dan tidak dieksekusi.
- Hasil dan status konsisten serta dapat dibaca dari GitHub.
- Deduplikasi, retry, timeout, dan prosedur stop terdokumentasi.
- Keterbatasan ChatGPT-side dijelaskan berdasarkan kemampuan nyata, bukan asumsi.

## Pelaporan
Laporkan file yang diubah/dibuat, commit SHA, bukti pengujian, kriteria yang PASS/FAIL/UNKNOWN, serta pekerjaan yang masih membutuhkan persetujuan. Jangan lanjut ke integrasi produksi atau tahap di luar cakupan ini.
