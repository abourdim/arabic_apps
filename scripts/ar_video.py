#!/usr/bin/env python3
"""Arabic 9:16 teaser, 20 s: the voice reads all the text, each word lights up when it is spoken, and the cuts follow the voice.

usage: python3 ar_video.py <teaser.json> <out_dir> [--plan] [--stills] [--fps 30] [--skip-frames] [--rate +15%]
       python3 ar_video.py --check                 which tools are found
  --plan     only record the voice and print the words and the cuts (a few seconds): do this first
  --stills   also draw two pictures per shot, on one sheet (<out_dir>/_work_<name>/stills.png), before the full render

The json is the one of skill-kit-atelier (name, lang "ar", project, 4 shots, end, 5 voice lines). See SKILL.md for the voice lines.
Makes <name>_9x16.mp4 (music), <name>_voix_9x16.mp4 (music + voice), <name>_voixseule_9x16.mp4 (voice).
"""
import argparse, json, math, os, pathlib, re, shutil, subprocess, sys, wave

HERE = pathlib.Path(__file__).resolve().parent
TPL = HERE.parent / 'templates'
KIT = pathlib.Path(os.environ.get('KIT_ATELIER') or HERE.parent.parent / 'skill-kit-atelier')   # music, mix, capture and logo come from the kit
HOME = pathlib.Path.home()
SR, LEAD, GAP = 48000, 0.1, 0.1            # the voice starts 0.1 s after the cut, and stops at least 0.1 s before the next one


def run(cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit(f'failed: {" ".join(map(str, cmd))[:400]}\n{r.stdout[-1500:]}\n{r.stderr[-2500:]}')
    return r


def edge_python():
    """A Python that can import edge_tts. The kit's venv was made for Python 3.10: after a system upgrade it only runs with the 3.10 inside the core22 snap."""
    venv, snap = HOME / '.local/share/skill-kit-atelier/venv', pathlib.Path('/snap/core22/current/usr')
    tries = [([sys.executable], {}), ([venv / 'bin/python'], {}), ([HOME / '.local/share/arabic-teaser/venv/bin/python'], {}),
             ([snap / 'bin/python3.10', '-s'], {'PYTHONHOME': str(snap), 'PYTHONPATH': str(venv / 'lib/python3.10/site-packages')})]
    for cmd, env in tries:
        if pathlib.Path(cmd[0]).exists() and not subprocess.run([*map(str, cmd), '-c', 'import edge_tts'], env={**os.environ, **env}, capture_output=True).returncode:
            return list(map(str, cmd)), {**os.environ, **env}
    return None


def is_word(s):
    return any(c.isalnum() for c in s)


def is_silent(s):
    """A caption nobody reads aloud: marked "silent", or a lone web address."""
    c = s.get('caption') or ''
    return bool(s.get('silent') or re.fullmatch(r'[\w.\-/:@?=&#]+\.[\w.\-/:@?=&#]+', c, re.A))


def screen_words(s):
    parts = [s.get('title'), s.get('highlight'), None if is_silent(s) else s.get('caption')]
    return [w for p in parts if p for w in p.split() if is_word(w)]


def match(cfg):
    """The promise of this skill: the voice reads everything on the screen. One voice word (a_b = two spoken words) per screen word."""
    shots, bad, lines = [*cfg['shots'], cfg['end']], [], []
    for k, s in enumerate(shots):
        scr = screen_words(s)
        line = (cfg.get('voice') or [''] * 5)[k] or ' '.join(x for x in (s.get('title'), s.get('highlight'), None if is_silent(s) else s.get('caption')) if x)
        say = [w for w in line.split() if is_word(w)]
        if len(scr) != len(say):
            bad.append(f'line {k + 1}: {len(scr)} words on the screen, {len(say)} in the voice\n   screen: {" | ".join(scr)}\n   voice:  {" | ".join(say)}')
        elif re.search(r'[0-9A-Za-z]', line):
            bad.append(f'line {k + 1}: write numbers and Latin names as they are said, in Arabic letters: {line}')
        lines.append(line)
    if bad:
        sys.exit('The voice must read all the text of the screen, word for word:\n' + '\n'.join(bad) +
                 '\nJoin spoken words that are one word on the screen with _ (12 -> اثنتا_عشرة, micro:bit -> مايكرو_بِت).')
    return lines


def voice(cfg, lines, vo, rate):
    cmd, env = edge_python() or sys.exit('edge-tts not found: see "Tools" in SKILL.md')
    vo.mkdir(parents=True, exist_ok=True)
    heard = json.loads(run([*cmd, HERE / 'ar_voice.py'], env=env, input=json.dumps({'lines': [s.replace('_', ' ') for s in lines], 'rate': rate, 'pitch': '+4Hz', 'out': str(vo)})).stdout)
    times = []
    for k, (line, h) in enumerate(zip(lines, heard), 1):
        n = [sum(map(is_word, w.split('_'))) for w in line.split() if is_word(w)]
        if sum(n) != len(h):
            sys.exit(f'line {k}: {sum(n)} words written but {len(h)} spoken: {" | ".join(w for _, _, w in h)}')
        i, t = 0, []
        for c in n:
            t.append([round(LEAD + h[i][0], 2), round(LEAD + h[i + c - 1][1], 2)]); i += c
        times.append(t)
        run(['ffmpeg', '-nostdin', '-y', '-i', vo / f'raw_{k}.mp3', '-ac', '1', '-ar', SR, vo / f'ar_{cfg["name"]}_{k}.wav'])
    return times


def plan_cuts(times, end_min):
    """Each shot lasts as long as its line, up to the next beat of the music (0.2 + 0.5 n s). What is left goes to the end card, then to the shots."""
    need = [t[-1][1] + GAP for t in times]
    beat = lambda x: round(0.2 + 0.5 * math.ceil((x - 0.2) / 0.5 - 1e-6), 2)
    cuts = [0.0]
    for k in range(4):
        cuts.append(beat(cuts[k] + max(2.2, need[k])))
    left = 20 - cuts[4] - max(end_min, need[4] + 0.4)
    if 20 - cuts[4] < need[4] + 0.3:
        sys.exit(f'The text is {cuts[4] + need[4] + 0.3 - 20:.1f} s too long for 20 s. Seconds per line: {[round(n, 1) for n in need]}. '
                 'Shorten the longest line (on the screen and in the voice), or try --rate +22%.')
    while left >= 0.5:                                    # one more beat for the shot that has the least air
        k = min(range(4), key=lambda i: cuts[i + 1] - cuts[i] - need[i])
        for j in range(k + 1, 5):
            cuts[j] = round(cuts[j] + 0.5, 2)
        left -= 0.5
    return cuts


def lufs(p):
    r = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', str(p), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True)
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1])


def page(cfg, src, work, cuts, times):
    work.mkdir(parents=True, exist_ok=True); (work / 'img').mkdir(exist_ok=True)
    c = json.loads(json.dumps(cfg)); c.update(cuts=cuts, words=times, qr=None)
    for s in (*c['shots'], c['end']):
        s['silent'] = is_silent(s)
    for k, s in enumerate(c['shots'], 1):
        if s.get('image'):
            f = (src / s['image']).resolve()
            f.exists() or sys.exit(f'shot {k}: picture not found: {f}')
            shutil.copy(f, work / 'img' / f'{k}_{f.name}'); s['image'] = f'img/{k}_{f.name}'
    if cfg['end'].get('qr'):
        c['qr'] = json.loads(run(['node', HERE / 'qr.js', cfg['end']['qr']]).stdout)
    shutil.copy(TPL / 'spoken.js', work); shutil.copy(KIT / 'assets/logo_wdiy.svg', work)
    out = work / 'teaser.html'
    out.write_text((TPL / 'teaser_ar.html').read_text().replace('/*CONFIG*/null/*END*/', json.dumps(c, ensure_ascii=False).replace('</', '<\\/')))
    return out


def stills(pg, work, cuts, times):
    from PIL import Image
    d = work / 'stills'; shutil.rmtree(d, ignore_errors=True)
    at = [round(x, 2) for k in range(5) for x in (cuts[k] + times[k][0][1], min((cuts + [20])[k + 1] - 0.05, cuts[k] + times[k][-1][1]))]
    run(['node', KIT / 'scripts/capture.mjs', pg, d, '30', '20', ','.join(map(str, at))])
    files = sorted(d.glob('*.png'), key=lambda p: float(re.findall(r'[\d.]+\d', p.stem)[0]))
    sheet = Image.new('RGB', (5 * 378 + 0, 2 * 672))
    for i, f in enumerate(files):
        sheet.paste(Image.open(f).convert('RGB').resize((378, 672)), (i // 2 * 378, i % 2 * 672))
    sheet.save(work / 'stills.png'); print(f'stills (top: first word, bottom: last word of each shot): {work / "stills.png"}')


def check():
    ok = True
    for name, found in [('node', shutil.which('node')), ('ffmpeg', shutil.which('ffmpeg')), ('chrome', os.environ.get('CHROME') or shutil.which('google-chrome') or shutil.which('chromium')),
                        ('skill-kit-atelier', (KIT / 'scripts/mixvo.py').exists() and KIT), ('edge-tts', (edge_python() or [None])[0]),
                        ('word check (optional)', next((p for p in [HOME / '.local/share/whisper-check/bin/python'] if p.exists()), None))]:
        ok &= bool(found) or 'optional' in name; print('✓' if found else '✗', name, found or 'NOT FOUND')
    for m in ('numpy', 'scipy', 'PIL'):
        try: __import__(m); print('✓', m)
        except ImportError: ok = False; print('✗', m, 'NOT FOUND')
    sys.exit(0 if ok else 1)


def main():
    if '--check' in sys.argv: check()
    ap = argparse.ArgumentParser(); ap.add_argument('config'); ap.add_argument('out_dir')
    ap.add_argument('--fps', type=int, default=30); ap.add_argument('--rate', default='+15%')
    for f in ('--plan', '--stills', '--skip-frames'): ap.add_argument(f, action='store_true')
    a = ap.parse_args()
    src = pathlib.Path(a.config).resolve(); cfg = json.loads(src.read_text()); name = cfg['name']
    assert cfg['lang'] == 'ar' and len(cfg['shots']) == 4, 'needs "lang": "ar" and exactly 4 shots, plus "end"'
    out = pathlib.Path(a.out_dir).resolve(); work = out / f'_work_{name}'; vo = work / 'vo'
    lines = match(cfg)
    times = voice(cfg, lines, vo, a.rate)
    cuts = plan_cuts(times, 7.5 if cfg['end'].get('qr') else 4.5)
    for k, s in enumerate([*cfg['shots'], cfg['end']]):
        e = (cuts + [20])[k + 1]
        print(f'{cuts[k]:5.1f} - {e:4.1f} s  ' + '  '.join(f'{w}@{t[0]:.1f}' for w, t in zip(screen_words(s), times[k])))
    (work / 'script.txt').write_text('\n'.join(s.replace('_', ' ') for s in lines) + '\n')
    if a.plan: return
    pg = page(cfg, src.parent, work, cuts, times)
    if a.stills: return stills(pg, work, cuts, times)

    frames, fp = work / 'frames', work / 'frames.json'
    key = json.dumps([cuts, times, a.fps])
    if not a.skip_frames:
        shutil.rmtree(frames, ignore_errors=True)
        r = run(['node', KIT / 'scripts/capture.mjs', pg, frames, a.fps, 20]); fp.write_text(key)
        if 'ready failed' in r.stderr or 'page logs' in r.stdout: sys.exit(r.stdout[-1500:] + r.stderr[-1500:])
    elif not fp.exists() or fp.read_text() != key:
        sys.exit('The word times changed since the pictures were drawn: render again without --skip-frames.')
    music, silence = work / 'music.wav', work / 'silence.wav'
    if not music.exists(): run([sys.executable, KIT / 'scripts/music.py', 'doux', music])
    with wave.open(str(silence), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(b'\0' * 4 * SR * 20)
    mix, n1 = re.subn(r'(?m)^CUTS = .*', f'CUTS = {cuts}', (KIT / 'scripts/mixvo.py').read_text())
    mix, n2 = re.subn(r'(?m)^LEAD = .*', f'LEAD = {LEAD}', mix)
    assert n1 == n2 == 1, 'mixvo.py of the kit changed: its CUTS and LEAD lines were not found'
    (work / 'mixvo.py').write_text(mix)
    h264 = ['-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p']; aac = ['-c:a', 'aac', '-b:a', '192k', '-ar', SR, '-shortest', '-movflags', '+faststart']
    first = out / f'{name}_9x16.mp4'
    run(['ffmpeg', '-nostdin', '-y', '-framerate', a.fps, '-i', frames / 'f_%04d.png', '-i', music, *h264, *aac, first])
    done = [first]
    for tag, bed in (('voix', music), ('voixseule', silence)):
        wav, mp4 = work / f'mix_{tag}.wav', out / f'{name}_{tag}_9x16.mp4'
        cmd = [sys.executable, work / 'mixvo.py', bed, 'ar', name, wav]
        run([*cmd, '0', vo]); run([*cmd, f'{-14 - lufs(wav):.2f}', vo])
        # its "runs past its shot" warning only sees the 0.8 s of silence after each line: plan_cuts already made the words fit.
        # Do not trim that silence at the last word's time: it cuts the last consonant.
        run(['ffmpeg', '-nostdin', '-y', '-i', first, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', *aac, mp4]); done.append(mp4)
    for f in done: print(f'{f}: {f.stat().st_size / 1e6:.1f} MB, {lufs(f):.1f} LUFS')


if __name__ == '__main__':
    main()
