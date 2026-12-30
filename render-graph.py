#!/usr/bin/env python3
"""Cadangan jika HyperFrames gagal: render template skill graph per frame.
Pakai: python3 render-graph.py contoh/pengikut.graph.json"""
import subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

SKILL = Path.home() / '.claude/skills/graph'
sys.path.insert(0, str(SKILL.resolve().parents[1] / 'kit'))
import anim

spec_path = Path(sys.argv[1]).resolve()
spec = anim.load_spec(spec_path, {'label': '', 'values': None, 'labels': [], 'final': None,
                                  'prefix': '', 'suffix': '', 'decimals': 0, 'dark': False})
dur = 4.0 + float(spec.get('hold', 0))
with tempfile.TemporaryDirectory() as tmp:
    work, frames = Path(tmp) / 'work', Path(tmp) / 'frames'
    anim.prepare(SKILL / 'template.html', spec, dur, work)
    frames.mkdir()
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto((work / 'index.html').as_uri())
        pg.evaluate('async () => { await document.fonts.ready; }')
        for i in range(round(dur * 30)):
            pg.evaluate('t => { window.__timelines.main.seek(t, false); }', i / 30)
            pg.screenshot(path=str(frames / f'{i:04d}.png'))
        b.close()
    out = spec_path.with_suffix('.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', str(frames / '%04d.png'),
                    '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', str(out)], check=True)
    anim.sheet(out, out.with_suffix('.sheet.jpg'))
    print(out)
