# Audit Batch 2 — 2026-12-23

Catatan sumber pemeriksaan: temuan README berasal dari README.md, temuan
lisensi dari file LICENSE, temuan manifest dari package.json, dan temuan
source dari struktur/file kode. Keempatnya tidak dicampur.
source_status: OBSERVED berarti source dibaca, bukan berhasil diuji.
test_status: NOT_TESTED untuk seluruh 13 repository batch ini.

## fahniazz/claude-shorts-skills
- Kelebihan/kekurangan/potensi: Kelebihan: dwibahasa, konteks Indonesia. Kekurangan: per skill belum dipetakan. Potensi: pipeline shorts.
- Commit: 63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee
- Temuan README: skill studio shorts vertikal dwibahasa Inggris-Indonesia.
- Lisensi: MIT. Kelebihan: konteks Indonesia. Kekurangan: kemampuan per
  skill belum dipetakan dari source. Potensi: pipeline shorts.
- Bukti: https://github.com/fahniazz/claude-shorts-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/README.md
  https://github.com/fahniazz/claude-shorts-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/LICENSE

## JuneYaooo/rea-video
- Kelebihan/kekurangan/potensi: Kelebihan: analisis referensi sistematis. Kekurangan: tidak membuat video. Potensi: tahap analisis teknik referensi untuk sintesis orisinal.
- Commit: 80deb2b46c09242aa3bf20fcd2ba65beb84c0345
- Temuan README: reverse-engineering video per shot, storyboard, rencana analisis;
  tekniknya dipelajari untuk menghasilkan video baru yang orisinal,
  bukan meniru atau merekonstruksi video referensi secara langsung. Lisensi: Apache 2.0. Kekurangan: hanya membedah.
- Bukti: https://github.com/JuneYaooo/rea-video/blob/80deb2b46c09242aa3bf20fcd2ba65beb84c0345/README.md
  https://github.com/JuneYaooo/rea-video/blob/80deb2b46c09242aa3bf20fcd2ba65beb84c0345/LICENSE

## hiwise/qm-muse-skill
- Kelebihan/kekurangan/potensi: Kelebihan: pasangan rea-video, verifikasi frame. Kekurangan: dokumentasi Mandarin. Potensi: workflow analisis teknik dan verifikasi untuk sintesis orisinal.
- Commit: 3544c4ffad04739438f002ea22456c5c7581d9b0
- Temuan README: skill analisis teknik video referensi per shot untuk Muse; tekniknya
  dipelajari untuk menghasilkan video baru yang orisinal, bukan meniru
  atau merekonstruksi video referensi secara langsung. Lisensi: MIT.
  Kekurangan: dokumentasi Mandarin.
- Bukti: https://github.com/hiwise/qm-muse-skill/blob/3544c4ffad04739438f002ea22456c5c7581d9b0/README.md
  https://github.com/hiwise/qm-muse-skill/blob/3544c4ffad04739438f002ea22456c5c7581d9b0/LICENSE

## Jakeschincariol/youtube-agent-skill
- Kelebihan/kekurangan/potensi: Kelebihan: tanpa kredensial/API key. Kekurangan: tanpa publikasi otomatis. Potensi: penulisan dan analisis channel.
- Commit: a2feb2104981a375ffd4f87ee04f4f5344ac43c6
- Temuan README: sebelas skill penulisan/analisis channel; tanpa signup,
  tanpa API key, tidak login, tidak menyentuh kredensial, belum ada fitur
  publikasi YouTube; pengguna yang mengunggah. Risiko OAuth/API hanya
  potensial jika dikembangkan, bukan kemampuan saat ini. Lisensi: MIT.
- Bukti: https://github.com/Jakeschincariol/youtube-agent-skill/blob/a2feb2104981a375ffd4f87ee04f4f5344ac43c6/README.md
  https://github.com/Jakeschincariol/youtube-agent-skill/blob/a2feb2104981a375ffd4f87ee04f4f5344ac43c6/LICENSE

## greensock/gsap-skills
- Kelebihan/kekurangan/potensi: Kelebihan: organisasi GreenSock. Kekurangan: fokus web, bukan render video. Potensi: motion antarmuka.
- Commit: aed9cfd3277740755f6bfc1155c7aa645403b760
- Temuan README: skill GSAP dari organisasi GreenSock easing dan timeline. Lisensi: MIT.
- Bukti: https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/README.md
  https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/LICENSE

## LottieFiles/motion-design-skill
- Kelebihan/kekurangan/potensi: Kelebihan: fondasi prinsip animasi. Kekurangan: panduan, bukan engine. Potensi: standar kualitas gerak.
- Commit: d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb
- Temuan README: timing, easing, 12 prinsip animasi. Lisensi: MIT.
- Bukti: https://github.com/LottieFiles/motion-design-skill/blob/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb/README.md
  https://github.com/LottieFiles/motion-design-skill/blob/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb/LICENSE

## EL4CTEO/blender-skills
- Kelebihan/kekurangan/potensi: Kelebihan: relevan pipeline Blender. Kekurangan: belum teruji headless. Potensi: scene building agentik.
- Commit: 04fbfe6f4e93a9c9df623144e4ba64e43645a58b
- Temuan README: 28 skill Blender, 45 headless tools (jumlah ESTIMATED).
  Lisensi: MIT. Kekurangan: kompatibilitas Blender 5.3.1 headless belum
  teruji.
- Bukti: https://github.com/EL4CTEO/blender-skills/blob/04fbfe6f4e93a9c9df623144e4ba64e43645a58b/README.md
  https://github.com/EL4CTEO/blender-skills/blob/04fbfe6f4e93a9c9df623144e4ba64e43645a58b/LICENSE

## remotion-dev/skills
- Kelebihan/kekurangan/potensi: Kelebihan: skill Remotion dari organisasi remotion-dev. Kekurangan: lisensi UNKNOWN. Potensi: menunggu kejelasan lisensi.
- Commit: 2d814248b8204fd4ee081ec67a8d334f020a3b88
- Status lisensi: UNKNOWN. Temuan manifest: package.json tanpa field
  license, private true, menunjuk monorepo remotion-dev/remotion
  packages/skills versi 4.0.551 (temuan OBSERVED, bukan bukti lisensi
  upstream berlaku). Remotion License upstream dua tingkat dicatat hanya
  sebagai rujukan, belum terbukti berlaku langsung pada repository ini.
- Bukti: https://github.com/remotion-dev/skills/blob/2d814248b8204fd4ee081ec67a8d334f020a3b88/README.md
  https://github.com/remotion-dev/skills/blob/2d814248b8204fd4ee081ec67a8d334f020a3b88/package.json

## sharriffajar/rustren
- Kelebihan/kekurangan/potensi: Kelebihan: render Rust tanpa browser. Kekurangan: AGPL-3.0 perlu penilaian integrasi. Potensi: dipelajari polanya.
- Commit: 6e65f053c232efcca14f2a00efad31117160a19b
- Temuan README: engine render video Rust tanpa browser. Lisensi:
  AGPL-3.0. AGPL tidak otomatis melarang semua penggunaan tertutup;
  kewajiban utama muncul saat distribusi karya turunan atau layanan
  jaringan versi modifikasi. Integrasi dinilai kasus per kasus.
- Bukti: https://github.com/sharriffajar/rustren/blob/6e65f053c232efcca14f2a00efad31117160a19b/README.md
  https://github.com/sharriffajar/rustren/blob/6e65f053c232efcca14f2a00efad31117160a19b/LICENSE

## bangtutorial/bang-motion
- Kelebihan/kekurangan/potensi: Kelebihan: konteks Indonesia. Kekurangan: cakupan belum dipetakan. Potensi: workflow motion agentik.
- Commit: c1aa65e921c970d858705fcb4a53a8294d1a4131
- Temuan README: skill motion design untuk AI coding agent. Lisensi: MIT.
- Bukti: https://github.com/bangtutorial/bang-motion/blob/c1aa65e921c970d858705fcb4a53a8294d1a4131/README.md
  https://github.com/bangtutorial/bang-motion/blob/c1aa65e921c970d858705fcb4a53a8294d1a4131/LICENSE

## tioprtma/yo-motion-lyric-skill
- Kelebihan/kekurangan/potensi: Kelebihan: lyric motion siap pakai. Kekurangan: nonkomersial. Potensi: referensi konsep.
- Commit: b4c87c11cc1d81f30b4f601171451378cd8dcd68
- Temuan README/source: skill motion lyric Remotion, skrip analisis
  audio, font Inter/Plus Jakarta Sans/Instrument Serif. Lisensi kode:
  PolyForm Noncommercial 1.0.0. Font berlisensi OFL-1.1 terpisah dan
  tidak mengubah batasan nonkomersial kode.
- Bukti: https://github.com/tioprtma/yo-motion-lyric-skill/blob/b4c87c11cc1d81f30b4f601171451378cd8dcd68/README.md
  https://github.com/tioprtma/yo-motion-lyric-skill/blob/b4c87c11cc1d81f30b4f601171451378cd8dcd68/LICENSE

## zainalsalamun/naltech-motion-skills
- Kelebihan/kekurangan/potensi: Kelebihan: standar anti-AI-slop. Kekurangan: aturan gaya, bukan alat render. Potensi: pedoman motion.
- Commit: ee6dfb3c3f7ab563f4c0d5c26b0020ee2741761e
- Temuan README: aturan motion anti-AI-slop, lima gaya animasi.
  Lisensi: MIT.
- Bukti: https://github.com/zainalsalamun/naltech-motion-skills/blob/ee6dfb3c3f7ab563f4c0d5c26b0020ee2741761e/README.md
  https://github.com/zainalsalamun/naltech-motion-skills/blob/ee6dfb3c3f7ab563f4c0d5c26b0020ee2741761e/LICENSE

## systoai-design/astra-animation
- Kelebihan/kekurangan/potensi: Kelebihan: pola film produk sinematik. Kekurangan: aset media/soundtrack tidak bebas. Potensi: sinematografi produk tanpa menyalin aset.
- Commit: a98742e1ba8f0e2a7da9d93cea3e846b8619a0f3
- Temuan README/LICENSE: skill film produk 3D sinematik, MIT dengan
  pengecualian file docs/media dan soundtrack yang tidak tercakup MIT.
- Bukti: https://github.com/systoai-design/astra-animation/blob/a98742e1ba8f0e2a7da9d93cea3e846b8619a0f3/README.md
  https://github.com/systoai-design/astra-animation/blob/a98742e1ba8f0e2a7da9d93cea3e846b8619a0f3/LICENSE

## URL bukti tambahan
- Remotion License upstream (rujukan, belum terbukti berlaku pada
  remotion-dev/skills): https://github.com/remotion-dev/remotion/blob/3cb38ad519f52c183ba31c63b7d7767aa7484ff6/LICENSE.md
- Lisensi font OFL-1.1 yo-motion-lyric-skill (disebut di README):
  https://github.com/tioprtma/yo-motion-lyric-skill/blob/b4c87c11cc1d81f30b4f601171451378cd8dcd68/README.md
- Pengecualian media dan soundtrack astra-animation (file LICENSE):
  https://github.com/systoai-design/astra-animation/blob/a98742e1ba8f0e2a7da9d93cea3e846b8619a0f3/LICENSE
