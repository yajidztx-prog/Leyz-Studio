# Repository Testing Roadmap — 2026-12-23

Dasar: 10 rekomendasi docs/utilization-plan.md. FFmpeg TESTED terpisah,
sepuluh rekomendasi NOT_TESTED. Tidak ada instalasi atau pengujian pada
tahap dokumentasi ini; Fase 0 belum dimulai.

Prinsip: uji kecil terpisah terukur, pemeriksaan source dan keamanan
seluruh 10 repository sebelum eksekusi, gerbang evaluasi tiap fase,
TESTED hanya setelah dijalankan dengan bukti.

## Fase 0 — Pemeriksaan source dan keamanan (10 repository)
Tujuan: memastikan isi, dependensi, dan risiko. Metode: baca struktur,
manifest, skrip. Indikator: laporan per repository. Risiko: skrip
berbahaya, kredensial. Gerbang: persetujuan sebelum fase berikutnya.

## Fase 1 — Skill ringan
Greensock/gsap-skills dan LottieFiles/motion-design-skill diterapkan
pada prototipe kecil; EL4CTEO/blender-skills diterapkan satu skill
headless pada Blender 5.3.1 terverifikasi, Cycles CPU.
Blender Skills dinilai dari kualitas hasil dan waktu pengerjaan
dibanding metode manual. Indikator: perbandingan visual dan waktu/RAM.
Risiko: kompatibilitas headless. Gerbang: evaluasi hasil.

## Fase 2 — Library terukur
Alchemist0823/three.quarks diukur ms/frame bertingkat di SwiftShader;
hasil SwiftShader tidak mewakili performa GPU sungguhan.
Librosa/librosa memerlukan gerbang persetujuan instalasi Python.
Indikator: angka beban dan hasil analisis audio sendiri.
Risiko: dependensi baru. Gerbang: persetujuan instalasi terpisah.

## Fase 3 — Engine dan alat
Browser-use/video-use diuji pada klip sendiri tanpa kredensial atau
akun pribadi pada pengujian awal; dependensi dan kebutuhan browser
diperiksa dahulu.
Staryone/motlab dan heygen-com/hyperframes dibandingkan adil: scene,
resolusi, durasi, fps, kualitas sama; waktu instalasi, setup, dan
render dipisahkan; dibandingkan jalur Three.js lokal dan GitHub.
Indikator: waktu per tahap dan kualitas. Risiko: klaim kecepatan.
Gerbang: evaluasi perbandingan.

## Fase 4 — Referensi teknik
JuneYaooo/rea-video dan hiwise/qm-muse-skill dipelajari teknik analisis
dan verifikasinya untuk creative synthesis orisinal, bukan replikasi
per shot, memakai video milik sendiri. Indikator: pola yang dapat
dipakai ulang. Risiko: meniru karya. Gerbang: evaluasi akhir.

Urutan prioritas: gsap-skills, motion-design-skill, blender-skills,
three.quarks, librosa, video-use, motlab, hyperframes, rea-video,
qm-muse-skill. Repository yang dibatasi (BLOCKED dalam arti tidak diuji pada roadmap
ini, bukan status katalog baru): muse-deck, mused, muse2gate karena
risiko sesi/kredensial dan ketentuan layanan; muse-hub-releases dan
remotion-dev/skills karena lisensi UNKNOWN; yo-motion-lyric-skill untuk
skenario komersial; rustren dan OpenMontage untuk skenario distribusi
tertutup/layanan jaringan tanpa penilaian AGPL; hackerlolord UNKNOWN;
dua proprietary RECORD_ONLY.
