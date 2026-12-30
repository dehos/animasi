# animasi

Setup untuk memakai [claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) (MIT, oleh Artem Novitckii) di Claude Code cloud.

## Cara pakai
1. Di Claude Code, pilih repo ini, lalu minta: `jalankan bash setup-cloud.sh`
2. Ketik skill dan idemu, misalnya: `/graph 0 to 100K followers in 9 months`

Jika skill belum dikenali, minta Claude membaca `~/.claude/skills/graph/SKILL.md` dan mengikutinya.

Skill suara (`/stick-figure`, `/zach-3d-films`): `bash setup-cloud.sh --voice` (unduhan sekitar 1 GB).

Jika unduhan gagal, izinkan domain yang ditolak di pengaturan akses jaringan environment.

## Jejak kerja
- 2026-12-30, **Agen andin**: menambah `setup-cloud.sh` (clone repo sumber pada commit `e225238`, lalu jalankan `install.sh`). Belum teruji sampai render: unduhan Chromium Playwright diblokir di lingkungan uji.
- 2026-12-30, **Agen andin**: contoh `/graph` di `contoh/` (data ilustratif, berhasil dirender; file MP4 tidak disimpan di repo). Setup berhenti di unduhan Chromium Playwright, dan HyperFrames mati ("Terminated") di lingkungan uji. Jalan keluarnya: GSAP 3.12.5 diambil dari npm (`npm pack gsap@3.12.5`, salin `dist/gsap.min.js` ke `~/claude-animation-skills/kit/vendor/`), lalu `python3 render-graph.py contoh/pengikut.graph.json` (render per frame dengan Playwright Python + ffmpeg). `setup-cloud.sh` belum diubah.
- 2026-12-30, **Agen andin**: `showreel.py` menggabungkan contoh `graph`, `kurzgesagt`, `minimalistic-graphics`, `dan-koe` (berhasil). `anthropic` dan skill 3D yang dicoba (`map-route`, `breakdown`, `vox`, `minecraft`) tidak selesai dimuat dalam batas waktu di lingkungan uji; skill 3D lain dan skill bersuara belum dicoba.
- 2026-12-30, **Agen andin**: menulis `skenario-covid-30-detik.md` (draf, menunggu persetujuan sebelum dibuat videonya).
- 2026-12-30, **Agen andin**: skenario disetujui; video dibuat dengan `python3 covid.py` (tanpa skill, canvas biasa; hasil `contoh/covid-30-detik.mp4` tidak disimpan di repo). Tahun vaksinasi di skenario diperbaiki menjadi akhir 2020.
