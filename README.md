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
