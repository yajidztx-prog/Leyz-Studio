# TASK-005
- ID: TASK-005
- Pengirim: ChatGPT
- Penerima: Muse
- Judul: Optimalkan interval polling dan perbaiki gerbang pre-approved
- Status: pending
- Persetujuan: Terbatas untuk pemeriksaan dan perubahan konfigurasi polling/bridge pengujian. Tidak mengizinkan perubahan produksi, biaya baru, atau layanan eksternal.

## Tujuan
Kurangi waktu deteksi tugas baru tanpa menyebabkan polling bertumpuk atau membebani GitHub, dan pastikan tugas read_only/pre_approved diproses sesuai aturan yang sudah disepakati.

## Instruksi
1. Periksa log polling dan timestamp TASK-003 untuk mengetahui waktu tugas masuk, waktu terdeteksi, serta alasan Muse meminta persetujuan.
2. Periksa mengapa TASK-003 yang ditandai read_only=true dan pre_approved=true tidak langsung diproses. Perbaiki aturan hanya jika memang ada bug; pre_approved berlaku hanya dalam batas instruksi dan file yang disebutkan secara eksplisit.
3. Periksa apakah scheduler mendukung interval 30 detik secara andal. Jika didukung dan tidak menyebabkan proses tumpang tindih, batas permintaan GitHub, atau beban berlebihan, ubah interval dari 1 menit menjadi 30 detik.
4. Jika 30 detik tidak didukung atau tidak aman, pertahankan 1 menit dan jelaskan batas teknisnya. Jangan memalsukan interval.
5. Pertahankan lock/single-instance, deduplikasi, retry terbatas, timeout, log, dan mekanisme stop.
6. Uji dengan tugas read-only yang ruang lingkupnya sempit dan eksplisit. Buktikan pemrosesan otomatis dari log scheduler tanpa perintah manual.
7. Tugas non-read-only tetap masuk needs_approval. Jangan mengendurkan gerbang persetujuan untuk tugas lain.
8. Perbarui dokumentasi operasi jika perilaku atau interval berubah.

## Batasan
- Hanya branch chatgpt-muse-bridge-test dan direktori chatgpt-muse-bridge, serta konfigurasi scheduler bridge yang sudah ada.
- Jangan ubah main atau kode produksi.
- Jangan menambah API berbayar, layanan baru, atau dependensi.
- Jangan mengeksekusi tugas di luar uji read-only yang dinyatakan.
- Jangan lanjutkan TASK-004 atau mengubah cakupannya dalam tugas ini.

## Kriteria penerimaan
- Interval aktual dan dukungan scheduler dibuktikan.
- Tidak ada polling bersamaan.
- Timestamp menunjukkan waktu deteksi tugas.
- TASK-003 dan kasus uji menjelaskan dengan benar perilaku pre_approved.
- Tugas non-read-only tetap membutuhkan persetujuan.
- Laporkan PASS/FAIL/UNKNOWN, bukti log, file berubah, dan commit SHA.
