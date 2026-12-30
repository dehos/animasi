#!/usr/bin/env python3
"""Cuplikan gabungan skill 2D (adegan bawaan, grafik pakai data contoh).
python3 showreel.py   -> ulangi sampai muncul 'SELESAI' (bisa dilanjutkan, berhenti tiap ~4 menit)."""
import functools, http.server, runpy, subprocess, sys, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright

SKILLS = Path.home() / '.claude/skills'
sys.path.insert(0, str((SKILLS / 'graph').resolve().parents[1] / 'kit'))
import anim

ROOT = Path(__file__).resolve().parent
OUT = ROOT / '.work'
NAMES = ['graph', 'kurzgesagt', 'minimalistic-graphics', 'dan-koe', 'anthropic']
FPS = 15
START = time.time()


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def prepare(name):
    spec = OUT / f'{name}.json'
    if name == 'graph':
        spec.write_text((ROOT / 'contoh/pengikut.graph.json').read_text())
    else:
        spec.write_text('{}')
    info = {}
    anim.render = lambda work, out: info.update(work=str(work))
    anim.sheet = lambda *a, **k: None
    old = anim.prepare

    def rec(template, s, dur, work, three=False):
        info['dur'] = dur
        old(template, s, dur, work, three)
    anim.prepare = rec
    sys.argv = ['build.py', str(spec)]
    try:
        runpy.run_path(str(SKILLS / name / 'build.py'), run_name='__main__')
    finally:
        anim.prepare = old
    return info


OUT.mkdir(exist_ok=True)
server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(OUT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
clips, failed = [], []
with sync_playwright() as p:
    browser = p.chromium.launch()
    for name in NAMES:
        clip = OUT / f'{name}.mp4'
        if clip.exists():
            clips.append(clip)
            continue
        frames = OUT / f'{name}.frames'
        frames.mkdir(exist_ok=True)
        try:
            info = prepare(name)
            page = browser.new_page(viewport={'width': 1080, 'height': 1920}, device_scale_factor=0.5)
            rel = Path(info['work']).relative_to(OUT).as_posix()
            page.goto(f'http://127.0.0.1:{server.server_port}/{rel}/index.html')
            page.wait_for_function('() => !!(window.__timelines && window.__timelines.main)', polling=200, timeout=60000)
            page.evaluate('async () => { await document.fonts.ready; }')
            for i in range(round(info['dur'] * FPS)):
                f = frames / f'{i:04d}.jpg'
                if f.exists():
                    continue
                if time.time() - START > 240:
                    print(f'jeda di {name} frame {i}, jalankan lagi')
                    sys.exit(0)
                page.evaluate('t => { window.__timelines.main.seek(t, false); }', i / FPS)
                page.screenshot(path=str(f), type='jpeg', quality=92, timeout=120000)
            page.close()
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', str(frames / '%04d.jpg'),
                            '-c:v', 'libx264', '-crf', '22', '-pix_fmt', 'yuv420p', str(clip)], check=True)
            clips.append(clip)
            print(f'{name} ok', flush=True)
        except Exception as e:
            failed.append(name)
            print(f'{name} GAGAL: {str(e)[:300]}', flush=True)
    browser.close()
lst = OUT / 'list.txt'
lst.write_text(''.join(f"file '{c}'\n" for c in clips))
(ROOT / 'contoh').mkdir(exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy',
                str(ROOT / 'contoh/showreel.mp4')], check=True)
print('SELESAI', len(clips), 'klip; gagal:', failed)
