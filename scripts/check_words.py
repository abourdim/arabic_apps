#!/usr/bin/env python3
"""Does the voice really say every word? Turns the sound back into text on this computer (faster-whisper) and compares it with the script.

usage: python3 check_words.py <script.txt> <video or sound>...      script.txt is written by ar_video.py in _work_<name>/
Use the voice-only video first (clearest), then the one with music (what people hear). About 1 to 3 minutes per file.
The recogniser misspells some words that are said correctly: a doubtful word is one to listen to, not proof of a mistake.
"""
import os, pathlib, re, subprocess, sys
VENV = pathlib.Path.home() / '.local/share/whisper-check/bin/python'
try:
    import faster_whisper, numpy as np
except ImportError:
    if not VENV.exists() or pathlib.Path(sys.prefix) == VENV.parent.parent:
        sys.exit('faster-whisper not found: see "Tools" in SKILL.md')
    os.execv(VENV, [str(VENV), __file__, *sys.argv[1:]])
from difflib import SequenceMatcher

NUM = 'صفر واحد اثن ثلاث اربع خمس ست سبع ثمان تسع عشر مايه مئه الف'.split()


def norm(s):
    s = re.sub('[\u064b-\u065f\u0670\u0640]', '', s)
    for a, b in (('أإآٱ', 'ا'), ('ى', 'ي'), ('ة', 'ه'), ('ؤ', 'و'), ('ئ', 'ي')):
        s = re.sub(f'[{a}]', b, s)
    return re.sub(r'[^\w\s]', ' ', s)


words = pathlib.Path(sys.argv[1]).read_text().split()
words = [w for w in words if norm(w).strip()]
model = faster_whisper.WhisperModel('small', device='cpu', compute_type='int8')
for f in sys.argv[2:]:
    pcm = subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    heard = ' '.join(x.text.strip() for x in model.transcribe(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768, language='ar', beam_size=5)[0])
    # compare letters, without spaces: the recogniser often joins or splits words
    ref, owner = '', []
    for i, w in enumerate(words):
        c = norm(w).replace(' ', ''); ref += c; owner += [i] * len(c)
    hit = [0] * len(words)
    for a, _, n in SequenceMatcher(None, ref, norm(heard).replace(' ', ''), autojunk=False).get_matching_blocks():
        for j in range(a, a + n): hit[owner[j]] += 1
    miss = []
    for i, w in enumerate(words):
        c = norm(w).replace(' ', '')
        number = re.search(r'\d', heard) and any(c.removeprefix('و').startswith(n) for n in NUM)     # heard as digits
        if hit[i] / len(c) < .6 and not number: miss.append(f'{w} (word {i + 1})')
    print(f'\n{pathlib.Path(f).name}\n  heard: {heard}\n  {len(words) - len(miss)}/{len(words)} words found' + (f'\n  listen to: {", ".join(miss)}' if miss else ''), flush=True)
