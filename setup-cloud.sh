#!/usr/bin/env bash
# Pasang skill animasi di Claude Code cloud (Linux). Tambahkan --voice untuk skill bersuara.
set -euo pipefail
SRC="$HOME/claude-animation-skills"
REV=e225238a715e5533c0c8f1579eb159a2b849760a

command -v ffmpeg >/dev/null || { (apt-get update -qq && apt-get install -y -qq ffmpeg) || (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg); }

[ -d "$SRC/.git" ] || git clone -q https://github.com/artemnovitckii/claude-animation-skills.git "$SRC"
git -C "$SRC" checkout -q "$REV"
bash "$SRC/install.sh" "$@"
