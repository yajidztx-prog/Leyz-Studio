# Repository Utilization Plan — 2026-12-23

Berdasarkan Deep Repository Audit Batch 1–4 atas 63 record. FFmpeg
dicatat terpisah sebagai TESTED. Sepuluh rekomendasi berikut NOT_TESTED.
Skor 1–5 bukan hasil pengujian: relevansi, manfaat, kemudahan,
kompatibilitas, risiko lisensi/keamanan (5 paling baik/aman).

## Tepat 10 rekomendasi
1. EL4CTEO/blender-skills — kumpulan skill. Skor 5,5,3,3,5. MIT.
2. staryone/motlab — fondasi potensial. Skor 5,5,3,2,5. MIT/Apache 2.0.
3. heygen-com/hyperframes — fondasi potensial. Skor 5,4,3,2,5. Apache 2.0.
4. Alchemist0823/three.quarks — Three.js, 3D & Visual Effects.
   Skor 5,4,3,2,5. MIT. SwiftShader UNKNOWN.
5. browser-use/video-use — skill/alat editing. Skor 4,4,3,2,5. MIT.
6. JuneYaooo/rea-video — referensi teknik analisis untuk creative
   synthesis, bukan replikasi per shot. Skor 4,4,4,3,5. Apache 2.0.
7. hiwise/qm-muse-skill — referensi pola verifikasi untuk sintesis
   orisinal. Skor 3,3,3,2,5. MIT.
8. greensock/gsap-skills — skill dari organisasi GreenSock.
   Skor 4,4,5,4,5. MIT.
9. LottieFiles/motion-design-skill — skill prinsip animasi.
   Skor 4,4,5,4,5. MIT.
10. librosa/librosa — fondasi analisis audio. Skor 4,4,3,3,5. ISC.

Dasar skor: relevansi dengan video/motion/3D/audio, manfaat kemampuan
baru, kemudahan skill vs engine, kompatibilitas berbukti (UNKNOWN rendah),
kejelasan lisensi dan keamanan.

## Lisensi berdasarkan skenario
AGPL-3.0 (rustren, OpenMontage): penggunaan internal, distribusi karya
turunan, dan versi modifikasi melalui jaringan dibedakan; kewajiban
source terutama pada distribusi dan layanan jaringan versi modifikasi.
Bukan larangan menyeluruh; penilaian per skenario konkret.

PolyForm Noncommercial 1.0.0 (yo-motion-lyric-skill): definisi resmi
Noncommercial Use menentukan; penggunaan pribadi tidak otomatis
diperbolehkan. Tidak dipakai untuk produksi komersial.

## Kompatibilitas perangkat
Kebutuhan skill dibedakan dari tool yang dijalankannya. SwiftShader tidak
disimpulkan dari WebGL. Android/Windows/Linux tidak dinyatakan tanpa
bukti dokumentasi/manifest. Belum terbukti berarti UNKNOWN.

## Batasan
Dua proprietary RECORD_ONLY, tidak masuk daftar penggunaan. Mirror
hackerlolord bukan sumber resmi. Tidak ada instalasi, eksekusi, atau
integrasi pada tahap ini.
