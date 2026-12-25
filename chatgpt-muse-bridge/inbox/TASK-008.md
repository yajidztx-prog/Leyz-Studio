# TASK-008: Implementasi Tahap 1 — Shared Schema dan Adapter TimelineIR

## Otorisasi
Pengguna secara eksplisit menyetujui implementasi Tahap 1 melalui ChatGPT pada 2026-12-25.
approved_by_user: true
Ruang lingkup persetujuan hanya pekerjaan yang dijelaskan dalam task ini. Persetujuan ini bukan izin untuk mengubah pipeline produksi, gerbang keamanan, scheduler, atau arsitektur di luar Tahap 1.

## Tujuan
Mewujudkan fondasi kontrak data bersama yang minimal antara brief dan TimelineIR, lalu membuktikan bahwa satu brief demonstrasi dapat dikonversi menjadi TimelineIR valid melalui adapter yang dapat diuji.

Topik demonstrasi: **Mengapa kotoran wombat berbentuk kubus?**
Gunakan penjelasan ilmiah yang hati-hati dan berbasis bukti yang sudah tersedia di repo atau sumber yang sudah digunakan proyek. Jangan mengarang fakta. Jika detail ilmiah tidak didukung bukti, tandai UNKNOWN dan jangan jadikan klaim pasti.

## Pekerjaan yang diizinkan
1. Periksa implementasi dan struktur yang relevan sebelum mengubah apa pun.
2. Gunakan kembali kontrak dan kode TimelineIR yang sudah ada, terutama `muse-foundation/src/timeline_ir.py` dan `creative_synthesis.py` jika memang cocok setelah diperiksa.
3. Implementasikan schema/kontrak bersama paling kecil yang diperlukan untuk:
   - brief input (id, topic, duration, format, language, constraints);
   - TimelineIR output (scene id, start, duration, visual, camera, transition, audio);
   - evidence/provenance dan status UNKNOWN bila field memuat klaim atau kandidat pengetahuan.
4. Implementasikan adapter tipis dari brief demonstrasi ke TimelineIR. Hindari membuat sistem orkestrasi umum pada tahap ini.
5. Tambahkan validasi yang dapat diuji: field wajib, tipe data, durasi positif, scene tidak tumpang tindih, urutan waktu konsisten, dan status UNKNOWN tidak boleh diam-diam berubah menjadi fakta.
6. Tambahkan unit test dan satu fixture/contoh brief demonstrasi wombat. Jalankan hanya test relevan yang diperlukan.
7. Laporkan file yang berubah, alasan, hasil test, keterbatasan, dan langkah berikutnya.

## Batasan keras
- Kerjakan hanya di branch `chatgpt-muse-bridge-test`.
- Jangan mengubah branch main/default branch atau kode/pipeline produksi.
- Jangan menghubungkan Knowledge Hub dan MQI pada task ini; integrasi keduanya adalah tahap berikutnya.
- Jangan mengimplementasikan orkestrator, auto-repair loop, renderer baru, atau QC visual/naratif pada task ini.
- Jangan mengubah scheduler/polling, approval/security gate, OPERATIONS.md, atau mekanisme bridge.
- Jangan menambah dependency, layanan/API berbayar, repository, atau dataset eksternal.
- Jangan menghapus data atau melakukan refactor luas.
- Jangan mengubah kontrak TimelineIR yang sudah dipakai komponen lain secara breaking. Jika perubahan kompatibilitas tidak dapat dihindari, hentikan dan buat analisis serta rekomendasi needs_approval.
- Perubahan harus kecil, terisolasi, dapat diuji, dan mudah dibatalkan.
- Jangan mengklaim keseluruhan ekosistem sudah terintegrasi atau siap produksi.

## Kriteria penerimaan PASS/FAIL
PASS hanya jika seluruh kondisi berikut terpenuhi:
1. Schema/kontrak bersama terdokumentasi dan tervalidasi otomatis.
2. Adapter menghasilkan TimelineIR valid dari brief demonstrasi wombat.
3. Test mencakup field wajib, nilai tidak valid, timeline overlap, urutan waktu, dan preservasi UNKNOWN.
4. Semua test relevan lulus.
5. Tidak ada dependency baru dan tidak ada perubahan pada main/default branch, pipeline produksi, scheduler, approval gate, atau bridge.
6. Laporan menyertakan daftar file yang berubah dan bukti test yang dijalankan.

FAIL/BLOCKED jika ada test gagal, kontrak lama harus diubah secara breaking, bukti ilmiah tidak cukup untuk membuat contoh yang jujur, atau batas ruang lingkup tidak dapat dipertahankan. Dalam kondisi itu, jangan memperluas pekerjaan; simpan analisis hambatan dan minta keputusan pengguna.

## Output
- Implementasi dan test hanya pada branch `chatgpt-muse-bridge-test`, dalam direktori proyek yang relevan setelah inspeksi.
- `chatgpt-muse-bridge/outbox/TASK-008-result.md`
- `chatgpt-muse-bridge/status/TASK-008.json`

Setelah selesai, perbarui status sesuai hasil sebenarnya: done hanya jika semua kriteria PASS; selain itu blocked atau needs_approval. Jangan menandai done hanya karena file berhasil dibuat.
