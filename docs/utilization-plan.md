# Repository Utilization Plan — 2026-12-23

Berdasarkan Deep Repository Audit Batch 1–4 atas 63 record. FFmpeg
dicatat terpisah sebagai TESTED. Sepuluh rekomendasi berikut NOT_TESTED.
Skor 1–5 bukan hasil pengujian: relevansi proyek, manfaat, kemudahan
implementasi, kompatibilitas perangkat, risiko lisensi/keamanan
(5 paling baik/aman). Kompatibilitas UNKNOWN jika belum ada bukti
dokumentasi atau manifest; kebutuhan skill dibedakan dari tool-nya.

## Klasifikasi
- Fondasi langsung: engine/library yang berpotensi menjadi bagian
  pipeline setelah uji terpisah. Motlab dan hyperframes adalah engine
  video berbasis kode, three.quarks library partikel Three.js, librosa
  library analisis audio; FFmpeg sudah TESTED. Alasan: kode mereka
  dijalankan sebagai bagian produksi, sehingga kompatibilitas dan beban
  harus terukur.
- Kumpulan skill: instruksi dan pola kerja untuk agent, bukan engine.
  Blender-skills memandu pembuatan scene Blender, gsap-skills easing dan
  timeline, motion-design-skill prinsip animasi, video-use alur editing.
  Alasan: nilainya pada pengetahuan prosedural; kebutuhan perangkat
  mengikuti tool yang dipandunya.
- Referensi: dipelajari teknik dan polanya untuk creative synthesis,
  bukan replikasi per shot. Rea-video untuk analisis referensi,
  qm-muse-skill untuk penguncian karakter, prompt, dan verifikasi frame.
  Alasan: tujuannya sintesis orisinal, bukan meniru karya.

## Tepat 10 rekomendasi

### 1. EL4CTEO/blender-skills — kumpulan skill, MIT
Skor 5,5,3,3,5. Relevansi dan manfaat tertinggi untuk pipeline Blender;
kemudahan sedang karena kompatibilitas headless belum terbukti;
kompatibilitas perangkat sebagian UNKNOWN; lisensi jelas.
Manfaat: scene building agentik. Kekurangan: Blender 5.3.1 headless
tanpa GPU belum teruji. Potensi: mempercepat produksi 3D.
Perangkat: skill dapat dibaca di mana saja; kompatibilitas platform tool Blender UNKNOWN tanpa bukti langsung,
GPU tidak wajib untuk Cycles CPU kita, rincian lain UNKNOWN.

### 2. staryone/motlab — fondasi potensial, MIT atau Apache 2.0
Skor 5,5,3,2,5. Relevansi dan manfaat tinggi; kompatibilitas rendah
karena UNKNOWN. Manfaat: live storyboard dan revisi tanpa screenshot.
Kekurangan: klaim kecepatan belum terukur. Potensi: engine video kode.
Perangkat: Android/Windows/Linux/GPU UNKNOWN.

### 3. heygen-com/hyperframes — fondasi potensial, Apache 2.0
Skor 5,4,3,2,5. Manfaat AI video editor untuk manusia dan agent;
perangkat UNKNOWN. Kekurangan: belum teruji di lingkungan kita.
Potensi: pipeline video berbasis kode. Perangkat: UNKNOWN.

### 4. Alchemist0823/three.quarks — fondasi, Three.js 3D & Visual Effects, MIT
Skor 5,4,3,2,5. Partikel Three.js relevan dengan renderer kita;
SwiftShader UNKNOWN, tidak disimpulkan dari WebGL.
Manfaat: partikel sinematik. Kekurangan: beban render belum diukur.
Potensi: efek visual film. Perangkat: GPU dan platform UNKNOWN.

### 5. browser-use/video-use — skill/alat editing, MIT
Skor 4,4,3,2,5. Editing footage agentik. Kekurangan: belum teruji.
Potensi: workflow editing. Perangkat: UNKNOWN.

### 6. JuneYaooo/rea-video — referensi teknik, Apache 2.0
Skor 4,4,4,3,5. Mempelajari analisis referensi, storyboard, pembedaan
shot untuk creative synthesis, bukan meniru per shot.
Kekurangan: hanya membedah. Potensi: tahap analisis orisinal.
Perangkat: sebagian UNKNOWN.

### 7. hiwise/qm-muse-skill — referensi teknik, MIT
Skor 3,3,3,2,5. Pola penguncian karakter, prompt, verifikasi frame
untuk sintesis orisinal. Kekurangan: dokumentasi Mandarin.
Potensi: verifikasi hasil. Perangkat: UNKNOWN.

### 8. greensock/gsap-skills — kumpulan skill dari organisasi GreenSock, MIT
Skor 4,4,5,4,5. Easing dan timeline, mudah diterapkan sebagai skill.
Kekurangan: fokus web. Potensi: standar gerak antarmuka dan motion.
Perangkat: skill ringan; tool web, GPU UNKNOWN.

### 9. LottieFiles/motion-design-skill — kumpulan skill, MIT
Skor 4,4,5,4,5. Timing, easing, 12 prinsip animasi.
Kekurangan: panduan, bukan engine. Potensi: standar kualitas gerak.
Perangkat: skill ringan, rincian UNKNOWN.

### 10. librosa/librosa — fondasi analisis audio, ISC
Skor 4,4,3,3,5. Sinkronisasi musik-visual dan beat detection.
Kekurangan: belum terpasang, butuh Python dan dependensi.
Potensi: audio-driven animation. Perangkat: Python, GPU tidak
dinyatakan wajib, platform rinci UNKNOWN.

## Lisensi berdasarkan skenario
AGPL-3.0 (rustren, OpenMontage): penggunaan internal, distribusi karya
turunan, dan versi modifikasi melalui jaringan dibedakan; kewajiban
source terutama pada distribusi dan layanan jaringan versi modifikasi.
Bukan larangan menyeluruh dan bukan kesimpulan hukum umum; penilaian
per skenario konkret.

PolyForm Noncommercial 1.0.0 (yo-motion-lyric-skill): definisi resmi
Noncommercial Use menentukan; penggunaan pribadi tidak otomatis
diperbolehkan. Tidak dipakai untuk produksi komersial.

## Batasan
Dua proprietary RECORD_ONLY, tidak masuk daftar penggunaan. Mirror
hackerlolord bukan sumber resmi. Tidak ada instalasi, eksekusi, atau
integrasi pada tahap ini.

## Alasan skor per faktor
Urutan faktor: relevansi, manfaat, kemudahan, kompatibilitas, risiko.
- blender-skills 5,5,3,3,5: langsung relevan dan bermanfaat; kemudahan
  dan kompatibilitas sedang karena headless belum terbukti; MIT aman.
- motlab 5,5,3,2,5: engine relevan dan bermanfaat; kompatibilitas
  UNKNOWN; lisensi MIT/Apache jelas.
- hyperframes 5,4,3,2,5: relevan; manfaat besar; perangkat UNKNOWN;
  Apache 2.0 aman.
- three.quarks 5,4,3,2,5: relevan Three.js; SwiftShader UNKNOWN;
  MIT aman.
- video-use 4,4,3,2,5: editing agentik bermanfaat; dependensi dan
  kebutuhan browser belum diperiksa; MIT aman.
- rea-video 4,4,4,3,5: teknik analisis mudah dipelajari; Apache 2.0.
- qm-muse-skill 3,3,3,2,5: pola verifikasi berguna; dokumentasi
  Mandarin menurunkan kemudahan; MIT aman.
- gsap-skills 4,4,5,4,5: skill ringan mudah diterapkan; MIT.
- motion-design-skill 4,4,5,4,5: prinsip animasi mudah dipelajari; MIT.
- librosa 4,4,3,3,5: analisis audio bermanfaat; butuh instalasi Python;
  ISC aman.
