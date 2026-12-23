# Perancangan Integrasi Knowledge Hub dengan Muse

Status: desain saja, belum diimplementasikan.

## Kondisi saat ini (OBSERVED)
- Muse membaca skill lokal dari ~/workspace/custom-skills/ (orchestrator video dan spesialis).
- Katalog dan indeks tersedia lokal di ~/workspace/leyz-studio/ dan di GitHub branch docs/repository-knowledge-hub.
- Muse dapat membaca file katalog/indeks dan repository GitHub read-only sebelum instalasi apa pun.

## Arsitektur yang direkomendasikan
1. Lapisan data: catalog/repositories.yaml sebagai sumber kebenaran, docs/knowledge-index.md sebagai indeks kebutuhan.
2. Lapisan pencarian: skill lokal knowledge-hub-search yang membaca katalog, mencocokkan capability_tags dengan kebutuhan produksi, memberi peringkat relevansi, fungsi, dependensi, kompatibilitas, lisensi, keamanan, status pengujian.
3. Lapisan seleksi: hasil teratas dijelaskan ke pengguna dengan alasan, keterbatasan, dan alternatif. RECORD_ONLY bukan rekomendasi, POSSIBLE_DUPLICATE dan risiko akun diberi peringatan, lisensi UNKNOWN diblokir untuk penggunaan, TESTED_LIMITED hanya berlaku pada ruang lingkup test_scope.
4. Lapisan pembacaan skill: Muse membaca SKILL.md dan source relevan secara read-only dari GitHub tanpa memasang semua repository.
5. Gerbang persetujuan: instalasi, eksekusi, penggunaan kode eksternal, dan integrasi masing-masing memerlukan persetujuan pengguna terpisah, folder terpisah, audit sebelum eksekusi.
6. Sintesis orisinal: teknik dari berbagai sumber digabungkan menjadi karya baru; analisis referensi hanya untuk mempelajari teknik, bukan menyalin atau merekonstruksi video referensi.

## Alur kerja
Kebutuhan produksi -> pencarian tag -> peringkat dan penyaringan keamanan -> penjelasan kandidat -> persetujuan pengguna -> audit source -> instalasi terbatas folder terpisah -> pengujian terukur -> evaluasi -> integrasi hanya bila disetujui.

## Risiko dan kesenjangan
- Dependensi, kompatibilitas, keamanan 57+ record masih UNKNOWN.
- Peringkat berbasis tag dapat melewatkan repository relevan.
- UNKNOWN: apakah skill pencarian lokal dapat dipicu otomatis pada semua jenis permintaan tanpa instruksi eksplisit.

## Rencana implementasi bertahap
Tahap A: skill pencarian lokal read-only. Tahap B: uji lima skenario. Tahap C: gerbang persetujuan dan audit. Tahap D: integrasi terbatas per kebutuhan.
