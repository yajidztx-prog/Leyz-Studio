# Audit Batch 4 — 2026-12-23

Kemampuan di bawah ini diklaim README kecuali dinyatakan diverifikasi
source; pemeriksaan source code mendalam belum dilakukan.
source_status: OBSERVED, test_status: NOT_TESTED untuk 14 repository.

## moccalatte/muse-deck
- Commit: bd71abc14ac6724423ae7852fec7aab941e59dae
- Catatan: MIT. Risiko: sesi multi-akun, installer belum ditandatangani, konfigurasi VPN. Tidak direkomendasikan instalasi/penggunaan sebelum audit keamanan dalam.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/moccalatte/muse-deck/blob/bd71abc14ac6724423ae7852fec7aab941e59dae/README.md
- Source: https://github.com/moccalatte/muse-deck/tree/bd71abc14ac6724423ae7852fec7aab941e59dae
- Bukti lisensi: https://github.com/moccalatte/muse-deck/blob/bd71abc14ac6724423ae7852fec7aab941e59dae/LICENSE

## yodeput/mused
- Commit: 5022a93523ae67a232b77c9b102dca1e2def58f2
- Catatan: MIT. Risiko: cookie sesi, protokol Muse tidak resmi/tidak berversi, risiko ketentuan layanan dan pembatasan akun. Tidak direkomendasikan sebelum audit keamanan dalam.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/yodeput/mused/blob/5022a93523ae67a232b77c9b102dca1e2def58f2/README.md
- Source: https://github.com/yodeput/mused/tree/5022a93523ae67a232b77c9b102dca1e2def58f2
- Bukti lisensi: https://github.com/yodeput/mused/blob/5022a93523ae67a232b77c9b102dca1e2def58f2/LICENSE

## h4rcakedv/muse2gate
- Commit: 00bf8406fd6f672077753857a1f6ace87b973fb7
- Catatan: MIT, bukan produk resmi. Risiko: token admin, cookie sesi, database, backup sesi sebagai kredensial sensitif. Kebocoran kredensial sesi atau token yang masih valid dapat memungkinkan akses tidak sah ke akun, bergantung pada cakupan hak aksesnya. Tidak direkomendasikan sebelum audit keamanan dalam.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/h4rcakedv/muse2gate/blob/00bf8406fd6f672077753857a1f6ace87b973fb7/README.md
- Source: https://github.com/h4rcakedv/muse2gate/tree/00bf8406fd6f672077753857a1f6ace87b973fb7
- Bukti lisensi: https://github.com/h4rcakedv/muse2gate/blob/00bf8406fd6f672077753857a1f6ace87b973fb7/LICENSE

## bungrahman/virtual-office-muse
- Commit: 621bf4c72294570cb97719b3f4d2d8855a97fe96
- Catatan: MIT dari file LICENSE; kemampuan menurut README.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/bungrahman/virtual-office-muse/blob/621bf4c72294570cb97719b3f4d2d8855a97fe96/README.md
- Source: https://github.com/bungrahman/virtual-office-muse/tree/621bf4c72294570cb97719b3f4d2d8855a97fe96
- Bukti lisensi: https://github.com/bungrahman/virtual-office-muse/blob/621bf4c72294570cb97719b3f4d2d8855a97fe96/LICENSE

## bndrwe/bob
- Commit: fa751c580499ac53bb37fe0824a94208cdcaca1f
- Catatan: MIT dari file LICENSE; kemampuan menurut README.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/bndrwe/bob/blob/fa751c580499ac53bb37fe0824a94208cdcaca1f/README.md
- Source: https://github.com/bndrwe/bob/tree/fa751c580499ac53bb37fe0824a94208cdcaca1f
- Bukti lisensi: https://github.com/bndrwe/bob/blob/fa751c580499ac53bb37fe0824a94208cdcaca1f/LICENSE

## andikachr/muse-hub-releases
- Commit: 67551812c3ff4872e585a7e35f3572a102b651ac
- Catatan: Lisensi UNKNOWN, source code tidak tersedia, tidak ada dasar menyimpulkan keamanan binary.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/andikachr/muse-hub-releases/blob/67551812c3ff4872e585a7e35f3572a102b651ac/README.md
- Source: https://github.com/andikachr/muse-hub-releases/tree/67551812c3ff4872e585a7e35f3572a102b651ac
- Bukti lisensi: https://github.com/andikachr/muse-hub-releases/blob/67551812c3ff4872e585a7e35f3572a102b651ac/LICENSE

## openai/plugins
- Commit: 7c2121373f1000ac735b246de91e5301d6f8a565
- Catatan: Lisensi ESTIMATED, file LICENSE ada tetapi isinya belum dibaca penuh; cakupan per plugin belum terverifikasi.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/openai/plugins/blob/7c2121373f1000ac735b246de91e5301d6f8a565/README.md
- Source: https://github.com/openai/plugins/tree/7c2121373f1000ac735b246de91e5301d6f8a565
- Bukti lisensi: https://github.com/openai/plugins/blob/7c2121373f1000ac735b246de91e5301d6f8a565/LICENSE

## emilkowalski/skills
- Commit: 82d613b20ae1ef6e8c1951232d8f8edabf784f95
- Catatan: MIT dari file LICENSE; kemampuan menurut README.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/README.md
- Source: https://github.com/emilkowalski/skills/tree/82d613b20ae1ef6e8c1951232d8f8edabf784f95
- Bukti lisensi: https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/LICENSE

## kelvinkn17/skills
- Commit: a8f100ace5aa55cde6bbb8ac3cc9625de5e8a11a
- Catatan: MIT dari file LICENSE; kemampuan menurut README.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/kelvinkn17/skills/blob/a8f100ace5aa55cde6bbb8ac3cc9625de5e8a11a/README.md
- Source: https://github.com/kelvinkn17/skills/tree/a8f100ace5aa55cde6bbb8ac3cc9625de5e8a11a
- Bukti lisensi: https://github.com/kelvinkn17/skills/blob/a8f100ace5aa55cde6bbb8ac3cc9625de5e8a11a/LICENSE

## coreyhaines31/marketingskills
- Commit: 52e78c716af775e50b80f72025413872aa0b09b5
- Catatan: MIT dari file LICENSE; kemampuan menurut README.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/README.md
- Source: https://github.com/coreyhaines31/marketingskills/tree/52e78c716af775e50b80f72025413872aa0b09b5
- Bukti lisensi: https://github.com/coreyhaines31/marketingskills/blob/52e78c716af775e50b80f72025413872aa0b09b5/LICENSE

## cookiy-ai/user-research-skill
- Commit: 12f0ce777af232bf3732adc7a4056375de779800
- Catatan: MIT dari file LICENSE; kemampuan menurut README.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/cookiy-ai/user-research-skill/blob/12f0ce777af232bf3732adc7a4056375de779800/README.md
- Source: https://github.com/cookiy-ai/user-research-skill/tree/12f0ce777af232bf3732adc7a4056375de779800
- Bukti lisensi: https://github.com/cookiy-ai/user-research-skill/blob/12f0ce777af232bf3732adc7a4056375de779800/LICENSE

## artemnovitckii/claude-animation-skills
- Commit: e225238a715e5533c0c8f1579eb159a2b849760a
- Catatan: MIT dari file LICENSE; kemampuan menurut README.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/artemnovitckii/claude-animation-skills/blob/e225238a715e5533c0c8f1579eb159a2b849760a/README.md
- Source: https://github.com/artemnovitckii/claude-animation-skills/tree/e225238a715e5533c0c8f1579eb159a2b849760a
- Bukti lisensi: https://github.com/artemnovitckii/claude-animation-skills/blob/e225238a715e5533c0c8f1579eb159a2b849760a/LICENSE

## Yusuke710/manim-skill
- Commit: a0048d9e265499038f34a9aa58ff16d306b5034c
- Catatan: MIT dari file LICENSE; kemampuan menurut README.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/Yusuke710/manim-skill/blob/a0048d9e265499038f34a9aa58ff16d306b5034c/README.md
- Source: https://github.com/Yusuke710/manim-skill/tree/a0048d9e265499038f34a9aa58ff16d306b5034c
- Bukti lisensi: https://github.com/Yusuke710/manim-skill/blob/a0048d9e265499038f34a9aa58ff16d306b5034c/LICENSE

## Camelmurder/Camel-Motion-pack
- Commit: f4deb6eaa7177a24a4a71478691f355d6522331b
- Catatan: MIT dari file LICENSE; kemampuan menurut README.
- Kelebihan/kekurangan/potensi: sesuai laporan Batch 4 yang disetujui;
  integrasi memerlukan pemeriksaan dependensi dan keamanan.
- Bukti README: https://github.com/Camelmurder/Camel-Motion-pack/blob/f4deb6eaa7177a24a4a71478691f355d6522331b/README.md
- Source: https://github.com/Camelmurder/Camel-Motion-pack/tree/f4deb6eaa7177a24a4a71478691f355d6522331b
- Bukti lisensi: https://github.com/Camelmurder/Camel-Motion-pack/blob/f4deb6eaa7177a24a4a71478691f355d6522331b/LICENSE
