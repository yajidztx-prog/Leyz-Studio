# TASK-007: Rancangan Integrasi TimelineIR, Knowledge Hub, dan MQI

## Tujuan
Menindaklanjuti rekomendasi TASK-006 dengan menyusun rancangan teknis integrasi tiga komponen inti Muse: TimelineIR, Knowledge Hub, dan MQI.

## Instruksi
Lakukan audit terhadap implementasi dan dokumentasi yang sudah ada. Susun rancangan integrasi yang konkret, minimal, dan kompatibel dengan arsitektur saat ini.

Rancangan harus menjelaskan:
1. Peran dan batas tanggung jawab TimelineIR, Knowledge Hub, dan MQI.
2. Alur data dari brief, pencarian pengetahuan, penyusunan TimelineIR, pemeriksaan MQI, hingga hasil evaluasi.
3. Kontrak data/interface yang diperlukan, termasuk field wajib, format, validasi, dan penanganan kegagalan.
4. Komponen atau kode yang sudah dapat digunakan kembali dan bagian yang benar-benar masih kurang.
5. Risiko kompatibilitas, performa CPU/RAM, dependensi, dan dampak terhadap kemampuan yang sudah ada.
6. Tahapan implementasi kecil yang dapat diuji, dengan kriteria PASS/FAIL yang terukur.
7. Rekomendasi apakah integrasi layak dimulai, beserta keputusan yang masih membutuhkan persetujuan pengguna.

## Batasan
- Ini tugas analisis dan rancangan saja.
- Jangan mengubah kode, konfigurasi, dependency, workflow, dataset, Knowledge Hub, atau pipeline produksi.
- Jangan memasang repository atau dependency baru.
- Jangan menjalankan ulang eksperimen lama yang hasilnya sudah tersedia.
- Gunakan bukti dari implementasi dan laporan yang ada. Tandai klaim yang belum terbukti sebagai UNKNOWN.
- Jangan menganggap komponen yang terpisah sudah terintegrasi.
- Jangan mengubah approval/security gate atau scheduler.
- Jangan mengerjakan TASK-004 atau TASK-005.

## Output
Buat hanya:
- chatgpt-muse-bridge/outbox/TASK-007-result.md
- chatgpt-muse-bridge/status/TASK-007.json

Laporan harus berisi ringkasan, temuan berbasis bukti, rancangan alur dan kontrak, risiko, tahapan implementasi, kriteria penerimaan, serta keputusan yang memerlukan persetujuan pengguna.

Setelah selesai, ubah status TASK-007 menjadi done. Jika ada hambatan, jelaskan dan gunakan status blocked atau needs_approval sesuai OPERATIONS.md.
