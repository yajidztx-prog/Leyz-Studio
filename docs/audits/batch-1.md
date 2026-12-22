# Audit Batch 1 — 2026-12-23

Label: OBSERVED = dibaca dari source; ESTIMATED = simpulan/klaim belum terukur;
UNKNOWN = belum ada bukti; NOT_TESTED = belum dijalankan (berbeda dari UNKNOWN).
Lisensi terbuka tidak sama dengan layak integrasi: kompatibilitas teknis,
dependensi, dan keamanan tetap harus diperiksa sebelum integrasi.

## FFmpeg/FFmpeg
- Commit diperiksa: `3c0cce2ed21c2b36ac48cae882cdeb6a9700ef7e` (2026-12-23)
- Bukti: https://github.com/FFmpeg/FFmpeg dan file LICENSE/README di root repository
- Lisensi OBSERVED: LGPL/GPL campuran per komponen/build
- Pengujian: TESTED di pipeline Leyz-Studio (FFmpeg 9.1)

## WyattBlue/auto-editor
- Commit diperiksa: `8f4e1655fd99a095e969d1be16caeefe9e90a5aa` (2026-12-23)
- Bukti: https://github.com/WyattBlue/auto-editor dan file LICENSE/README di root repository
- Lisensi OBSERVED: Unlicense (public domain)
- Pengujian: NOT_TESTED

## staryone/motlab
- Commit diperiksa: `947330e9630d8638347d7e72af10e18586cc1fef` (2026-12-23)
- Bukti: https://github.com/staryone/motlab dan file LICENSE/README di root repository
- Lisensi OBSERVED: MIT atau Apache 2.0 (LICENSE-MIT + LICENSE-APACHE, diverifikasi ulang 2026-12-23; pemeriksaan awal hanya mencari LICENSE/LICENSE.md sehingga terlewat)
- Pengujian: NOT_TESTED; klaim performa ESTIMATED

## heygen-com/hyperframes
- Commit diperiksa: `a17498574be080ab671b40239492b74cc8ce4b28` (2026-12-23)
- Bukti: https://github.com/heygen-com/hyperframes dan file LICENSE/README di root repository
- Lisensi OBSERVED: Apache 2.0
- Pengujian: NOT_TESTED

## browser-use/video-use
- Commit diperiksa: `43cfc566833548093455c9d4a46bd69913b7e552` (2026-12-23)
- Bukti: https://github.com/browser-use/video-use dan file LICENSE/README di root repository
- Lisensi OBSERVED: MIT
- Pengujian: NOT_TESTED

## calesthio/OpenMontage
- Commit diperiksa: `4daa0566053be270ee6109dee0b0c940bcce7301` (2026-12-23)
- Bukti: https://github.com/calesthio/OpenMontage dan file LICENSE/README di root repository
- Lisensi OBSERVED: AGPL-3.0 (copyleft kuat, risiko integrasi tertutup)
- Pengujian: NOT_TESTED

## anthropics/skills
- Commit diperiksa: `719bc4d770751e89b8937629f83a2f87bcdef070` (2026-12-23)
- Bukti: https://github.com/anthropics/skills dan file LICENSE/README di root repository
- Lisensi OBSERVED: Per-skill: LICENSE.txt di folder skill (mis. skills/pdf Apache 2.0); tidak diasumsikan satu lisensi untuk semua
- Pengujian: NOT_TESTED

## openai/skills
- Commit diperiksa: `49f948faa9258a0c61caceaf225e179651397431` (2026-12-23)
- Bukti: https://github.com/openai/skills dan file LICENSE/README di root repository
- Lisensi OBSERVED: LICENSE ada; repository deprecated menurut README
- Pengujian: NOT_TESTED

## ManimCommunity/manim
- Commit diperiksa: `a3176232eb267ff6990bde7856f607641720a00d` (2026-12-23)
- Bukti: https://github.com/ManimCommunity/manim dan file LICENSE/README di root repository
- Lisensi OBSERVED: MIT
- Pengujian: NOT_TESTED

## motion-canvas/motion-canvas
- Commit diperiksa: `7b91435c301d530351dcf5ebb91dd139c002e405` (2026-12-23)
- Bukti: https://github.com/motion-canvas/motion-canvas dan file LICENSE/README di root repository
- Lisensi OBSERVED: MIT
- Pengujian: NOT_TESTED

## librosa/librosa
- Commit diperiksa: `052e15f59e858bc32effb31323284a73314eb0c3` (2026-12-23)
- Bukti: https://github.com/librosa/librosa dan file LICENSE/README di root repository
- Lisensi OBSERVED: ISC
- Pengujian: NOT_TESTED

## nextlevelbuilder/ui-ux-pro-max-skill
- Commit diperiksa: `dfb47a4fd6861a50da10e1591ea78d74fe583e1b` (2026-12-23)
- Bukti: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill dan file LICENSE/README di root repository
- Lisensi OBSERVED: MIT
- Pengujian: NOT_TESTED

## WordPress/openverse
- Commit diperiksa: `a361cd4671a510b429604fa65b2713b305b85469` (2026-12-23)
- Bukti: https://github.com/WordPress/openverse dan file LICENSE/README di root repository
- Lisensi OBSERVED: MIT untuk kode; lisensi aset per item
- Pengujian: NOT_TESTED

## bungrahman/muse-video-skills
- Commit diperiksa: `18c6970ea2a3115528c2b378a31c4d0c7cfe24fd` (2026-12-23)
- Bukti: https://github.com/bungrahman/muse-video-skills dan file LICENSE/README di root repository
- Lisensi OBSERVED: MIT
- Pengujian: NOT_TESTED
