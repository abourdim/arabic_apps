---
name: arabic-teaser
description: Make lively Arabic teaser videos (9:16, 20 s) and the Arabic text that goes with them, for any project - a male voice that reads every word on the screen, captions that light up word by word in time with it, cuts on the beat, and a check that no word was skipped. Use this whenever the user wants something in Arabic for a project (teaser, reel, promo video, voice-over, poster or post text), wants the Arabic version of a French or English video, says an Arabic video or voice is slow, sleepy, flat, wrong or does not read all the text, or says "same Arabic as NEO", "version arabe", "teaser en arabe" or "بالعربية". With skill-kit-atelier, use this one for the Arabic videos instead of make_video.py.
---

# arabic-teaser

The recipe comes from the Robot NEO micro:bit teaser. The first Arabic version was a translation laid over the French video: the
user found that it "sleeps" and "does not read the whole text". The version made this way was judged excellent. What made the difference:

1. **The voice reads everything the viewer sees.** A caption that is not spoken feels like a mistake. The script refuses to render otherwise.
2. **The voice sets the timing.** Arabic lines are longer or shorter than the French ones, so fixed shots leave dead air or cut words.
3. **Each word lights up when it is spoken**, and key words turn yellow: the eye follows the voice, which also helps new readers.
4. **The picture reacts to the words**: cuts on the beat, a punch at each cut, a close-up when a part is named.

## Steps

1. **Read the project**: what exists, what was really tested. Never say more than the truth (no "real robot" if none was built).
2. **Write the Arabic first as speech, then put it on the screen.** Read [references/arabic-text.md](references/arabic-text.md) before writing.
   Start from the idea, not from the French sentence. 3 to 6 words per shot.
3. **Make the json** (below), in the project's video sources, with the pictures beside it.
4. **Ask before the voice goes online**: the 5 lines are sent to Microsoft (edge-tts, voice Hamed). A yes for the same text holds for its corrections.
5. **`--plan`** (seconds): prints when each word is spoken and where the cuts fall. Fix the text here, it is free.
6. **`--stills`** (about a minute): first and last word of each shot on one sheet. Look at it: text on one line, nothing cut off, Latin names in the right order.
7. **Full render** (10 to 15 minutes, in the background), then **`check_words.py`**.
8. **Give it to the user to listen to.** You cannot judge the tone. Say that an Arabic speaker should read the text before it is posted.
   Publishing and posting each need their own yes.

```
S=~/.claude/skills/arabic-teaser/scripts
python3 $S/ar_video.py teaser_ar.json out --plan
python3 $S/ar_video.py teaser_ar.json out --stills        # out/_work_<name>/stills.png
python3 $S/ar_video.py teaser_ar.json out                 # 3 videos: music, music + voice, voice only
python3 $S/check_words.py out/_work_<name>/script.txt out/<name>_voixseule_9x16.mp4 out/<name>_voix_9x16.mp4
```

`_work_<name>/` holds the frames and sounds: never commit it, delete it when the user is happy. `--skip-frames` redoes only the sound, if the word times did not change.

## The json

Same file as skill-kit-atelier, so its projects work after adapting the voice lines. Full example: [examples/teaser_enfants_ar.json](examples/teaser_enfants_ar.json).

```json
{"name": "teaser_ar", "lang": "ar", "project": "روبوت NEO",
 "shots": [{"image": "img/robot.png", "motion": "zoom", "title": "40 ضوءًا،", "highlight": "وعينان متحركتان!",
            "zoom_on": {"word": 3, "x": 0.5, "y": 0.25, "scale": 1.7}, "label": "محاكاة"}],
 "end": {"title": "كتاب المهام", "highlight": "مجاني!", "caption": "امسح الرمز", "qr": "https://example.org/ar"},
 "voice": ["أربعون ضوءًا، وعينان متحرّكتان!", "…", "…", "…", "كتاب المهام مجّاني! امسح الرمز!"]}
```

- Exactly 4 `shots`, then `end`, and 5 `voice` lines.
- **One voice word per screen word**, in the same order: title, highlight, caption. Join with `_` when several spoken words are one word on the screen:
  `12` → `اثنتا_عشرة`, `micro:bit` → `مايكرو_بِت`. Signs alone (`·` `—`) do not count. Numbers and Latin names are written as they are said.
- A caption that is only a web address is not read. `"silent": true` does the same for another caption: use it rarely.
- `motion`: `zoom`, `pan`, `rise`, `spin`, `none`. `zoom_on`: the camera jumps to a detail when word n is spoken (x, y from 0 to 1 in the picture area).
- `label`: small honest note, such as « محاكاة » (simulation). `qr`: draws the code on the end card, which then stays at least 7.5 s.
- Text too long: the script says by how much, and the seconds per line. Shorten the screen and the voice together; `--rate +22%` is the last resort.

## A hand-made video page

For a page with its own animation (a moving board, a 3D robot), keep the page and add only the Arabic timing: [references/custom-page.md](references/custom-page.md).

## Reading the word check

The recogniser works on this computer and makes spelling mistakes of its own, mostly on brand names, duals and numbers. Compare the voice-only file first.
If a word is doubtful in both files, try another spelling of that line (vowel marks, a comma before it), listen to the plan again and check again.
Report it as "every word was found" or "listen to these words", never as proof that it sounds right.

## Tools

`python3 scripts/ar_video.py --check` lists what is found. Music, mixing, capture and logo come from skill-kit-atelier, expected in the folder next to
this one (or `KIT_ATELIER=`). Also: Chrome, Node 22+ with npm (QR code), ffmpeg, python3 with numpy, scipy and Pillow. Downloads need the user's yes:

```
python3 -m venv ~/.local/share/arabic-teaser/venv && ~/.local/share/arabic-teaser/venv/bin/pip install "edge-tts>=7.2"
python3 -m venv ~/.local/share/whisper-check && ~/.local/share/whisper-check/bin/pip install faster-whisper     # word check, about 870 MB with its model
```
