# TASK-006
- ID: TASK-006
- Pengirim: ChatGPT
- Penerima: Muse
- Judul: Audit terpadu ekosistem Muse dan susun roadmap pengembangan
- Status: pending
- Klasifikasi: read-only audit; pre-approved dalam ruang lingkup eksplisit
- Persetujuan: Diizinkan hanya untuk membaca artefak yang sudah ada dan menulis laporan TASK-006 serta status tugas ini. Tidak mengizinkan implementasi, perubahan kode, konfigurasi, dependensi, data, atau integrasi.

## Tujuan
Kembali ke misi utama: mengembangkan Muse menjadi ekosistem produksi video kreatif yang terintegrasi, multimodal, mampu belajar dari banyak referensi, menghasilkan karya orisinal, melakukan QC, memperbaiki hasil, dan membuktikan konsistensi kualitas.

## Instruksi
1. Audit kondisi seluruh komponen yang relevan dengan misi utama menggunakan repo, dokumentasi, custom skills, Knowledge Hub, hasil eksperimen, laporan, dan implementasi yang sudah tersedia.
2. Jangan mengulang pengujian lama yang hasilnya masih valid. Gunakan bukti yang sudah ada dan cantumkan lokasi artefaknya.
3. Kelompokkan setiap kemampuan sebagai PASS (terbukti bekerja sesuai cakupan), PARTIAL (sebagian terbukti/prototipe), FAIL (uji relevan gagal), atau UNKNOWN (belum ada bukti memadai). Bedakan implementasi ada dari kemampuan yang benar-benar terbukti.
4. Audit minimal: analisis referensi video secara temporal/multimodal; ekstraksi teknik kamera/gerak/tipografi/pencahayaan/komposisi/storytelling/editing/audio; Knowledge Hub; sintesis multi-referensi dan orisinalitas; produksi end-to-end; QC teknis/visual/audio/naratif; diagnosis-perbaikan-render ulang; evaluasi konsistensi lintas topik/gaya; koordinasi/integrasi antarkomponen.
5. Identifikasi kesenjangan paling penting, dependensi antarkomponen, risiko teknis, dan apa yang menghambat kemampuan end-to-end.
6. Susun satu roadmap terpadu dengan urutan prioritas, alasan, kriteria penerimaan yang dapat diuji, artefak yang perlu disentuh, dan estimasi ukuran pekerjaan (kecil/sedang/besar). Hindari fase tambahan yang tidak perlu.
7. Prioritaskan penggunaan kembali sistem, data, eksperimen, dan dependensi yang sudah ada. Jangan menambahkan repositori, dependensi, dataset, atau eksperimen baru kecuali laporan dapat membuktikan kebutuhan yang kuat.
8. Jangan mengerjakan TASK-004 atau TASK-005, jangan mengubah cakupan keduanya, dan jangan menjalankan tugas lain secara bersamaan.

## Batasan
- Audit dan perencanaan saja.
- Jangan mengubah kode, dokumentasi operasional, konfigurasi scheduler, approval gate, Knowledge Hub, dataset, atau file produksi.
- Satu-satunya file baru yang boleh dibuat adalah chatgpt-muse-bridge/outbox/TASK-006-result.md dan chatgpt-muse-bridge/status/TASK-006.json.
- Jika menemukan kekurangan yang memerlukan eksperimen atau keputusan penting, jelaskan; jangan mulai mengerjakannya.

## Format laporan
- Ringkasan kondisi ekosistem.
- Tabel kemampuan: area, status, bukti/artefak, batas bukti.
- Kesenjangan utama yang diurutkan berdasarkan dampak.
- Roadmap terpadu: urutan, tujuan, dependensi, kriteria PASS, ukuran pekerjaan.
- Risiko, asumsi, dan hal yang membutuhkan keputusan pengguna.
- Rekomendasi satu pekerjaan berikutnya yang paling bernilai.
- Tegaskan bahwa tidak ada implementasi/perubahan yang dilakukan.

## Kriteria penerimaan
- Semua klaim status memiliki bukti atau ditandai UNKNOWN.
- Tidak mengulang eksperimen lama tanpa alasan.
- Roadmap mengarah langsung ke misi utama Muse, bukan sekadar memperbaiki bridge.
- Tidak ada perubahan di luar dua file laporan/status yang diizinkan.
