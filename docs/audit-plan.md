# Deep Repository Audit Plan

Sistem audit lima lapis per repository:
1. Source Audit — README, LICENSE, struktur folder, konfigurasi, file kunci.
2. Capability Audit — fitur/perintah/API nyata vs klaim dokumentasi.
3. Technical Audit — teknologi, dependensi, runtime, risiko keamanan dasar.
4. Practical Test — hanya lisensi terbuka + aman; tujuan, langkah,
   lingkungan, hasil, bukti. Jika tidak memungkinkan: UNKNOWN/NOT_TESTED.
5. Knowledge Extraction — pola/teknik yang bisa dipakai ulang untuk seluruh
   ekosistem Leyz-Studio, bukan hanya Muse.

Aturan: label OBSERVED/ESTIMATED/UNKNOWN dengan bukti URL file/kode;
OBSERVED tidak berarti berhasil dijalankan; jangan jalankan kode sebelum
pemeriksaan keamanan dasar; jangan integrasi/salin kode/aset sebelum
kelayakan teknis dan lisensi jelas; repository proprietary hanya dicatat,
tidak diuji/digunakan; tiap batch dilaporkan dan dievaluasi sebelum
ditulis ke dokumentasi; hanya branch docs/repository-knowledge-hub.

Batch 1 (fondasi lintas kategori): FFmpeg/FFmpeg, WyattBlue/auto-editor,
staryone/motlab, heygen-com/hyperframes, browser-use/video-use,
calesthio/OpenMontage, anthropics/skills, openai/skills,
ManimCommunity/manim, motion-canvas/motion-canvas, librosa/librosa,
nextlevelbuilder/ui-ux-pro-max-skill, WordPress/openverse,
bungrahman/muse-video-skills.
Batch 2: skill produksi dan motion. Batch 3: library dan alat.
Batch 4: ekosistem Muse dan agent. Dicatat saja: imMamdouhaboammar/
motion-graphics-skills, mattypark/Motion-graphics-skill (proprietary/all
rights reserved). UNKNOWN: hackerlolord/roblox-shorts-skill-suite.
POSSIBLE_DUPLICATE: artemnovitckii/animation-skills.
