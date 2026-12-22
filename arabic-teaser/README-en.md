<img src="assets/logo_wdiy.svg" alt="workshop-diy" height="80">

# arabic-teaser — Arabic videos that speak, move and skip nothing

**powered by [workshop-diy.org](https://workshop-diy.org)**

[Français](README.md) · English

A skill for [Claude Code](https://claude.com/claude-code). From four pictures and five sentences, it makes a vertical 20-second teaser in Arabic: a lively male voice reads **every word on the screen**, each word lights up as it is spoken, and the shots change on the beat.

![Test on the hexapod robot: first and last word of each shot](assets/example.jpg)

*Top: the first word of each shot is spoken. Bottom: the last one. Pictures: [hexapod robot](https://github.com/abourdim/hexapod-robot).*

First video made with this recipe: [Robot NEO micro:bit, in Arabic](https://abourdim.github.io/microbit_robots/4wd_microbit_robot_1s/docs/teaser/teaser-ar.html).

## Where it comes from

The first Arabic NEO teaser was a translation laid over the French video. The verdict was short: *"it sleeps and does not read the whole text"*. Looking closer, there were four separate problems:

- the voice skipped words that were on the screen (the age, "scan the code");
- it took 2.6 to 3.5 seconds for lines of 4 or 5 words;
- it ran "micro:bit" and "robot" together into one blurred word;
- the shots kept the length of the French sentences.

Each choice below answers one of them.

## The important choices

### 1. The voice must read the whole screen, and the tool enforces it
A written rule gets forgotten, so this one is a check. The script counts the words of the screen and of the voice, line by line. If they differ, it shows both lists and **refuses to make the video**. Only a web address may stay silent.

*The price:* the text must be short. You cannot hide a long caption under a short voice.

### 2. The voice decides the length of each shot
Usually the pictures are cut first and the voice has to fit. Here the voice is recorded first, with the exact time of each word, and then the cuts are placed. No dead air, no cut sentence. If the text does not fit in 20 seconds, the tool says by how much, before drawing anything.

### 3. Every cut falls on a beat
The music runs at 120 beats per minute, one beat every half second. Each shot ends on the first beat after its sentence. The ear hears a rhythm, although the shots have different lengths.

### 4. Words light up one by one
They wait in grey, turn black with a small jump when they are spoken, and the key words are painted yellow, from right to left.

*Why grey and not hidden?* An empty first frame makes a poor thumbnail, and many people watch without sound: they must be able to read ahead.

### 5. The Hamed voice, a little faster
The earlier offline voice (Piper "Kareem") was slow and slurred the Latin names. Hamed (Microsoft) sounds more natural; it is set to +15 % speed and a slightly higher pitch.

*The price:* the sentences go to an online service. The skill therefore asks for your agreement before sending them.

### 6. Write as it is said, show as it is read
"12" on the screen is two words in the voice. An underscore joins them: `اثنتا_عشرة` lights up "12". The same goes for `مايكرو_بِت` and "micro:bit". The screen stays easy to read, the voice stays right, and both stay in step.

### 7. Almost no vowel marks
Fully vocalised text made the earlier voice stiff. Only a word that comes out wrong gets marks, or a comma to separate it from the next one. «أنت تبرمجه» was misheard; «أنتَ، تُبَرمِجُه» is clear, and it stresses "**you** program it".

### 8. A machine listens again, on your computer
Claude cannot hear. So a speech recogniser, running offline, turns the finished video back into text and compares it with the script.

*Its limit:* it misspells some words that are said correctly. It finds missing words; it does not judge the tone. A person must still listen.

### 9. The words start the action
The bumpers flash on "feels the bumps", the camera jumps to the eyes on "two eyes". Movement without a reason tires people; movement that shows the spoken word explains it.

### 10. Nothing untrue
The word "real" was removed from the NEO teaser because no robot had been built yet. Simulated pictures carry the label « محاكاة » (simulation).

### 11. Same project file as the workshop kit
The skill reads the `teaser.json` of [skill-kit-atelier](https://github.com/abourdim/skill-kit-atelier) and reuses its music, mixing and logo. An existing kit only needs its Arabic sentences adapted.

## Install

```
git clone https://github.com/abourdim/skill-kit-atelier ~/.claude/skills/skill-kit-atelier
git clone https://github.com/abourdim/arabic_apps.git
cp -r arabic_apps/arabic-teaser ~/.claude/skills/
python3 -m venv ~/.local/share/arabic-teaser/venv
~/.local/share/arabic-teaser/venv/bin/pip install "edge-tts>=7.2"
python3 ~/.claude/skills/arabic-teaser/scripts/ar_video.py --check
```

You also need Chrome, Node 22+ with npm, ffmpeg, and Python 3 with `numpy`, `scipy` and `Pillow`. For the word check (optional, about 870 MB):

```
python3 -m venv ~/.local/share/whisper-check
~/.local/share/whisper-check/bin/pip install faster-whisper
```

Then, in Claude Code: "Make the Arabic teaser for this project".

## Use it without Claude

```
python3 scripts/ar_video.py examples/teaser_enfants_ar.json out --plan     # voice and cuts, a few seconds
python3 scripts/ar_video.py my_teaser.json out --stills                    # ten pictures on one sheet
python3 scripts/ar_video.py my_teaser.json out                             # the three videos, about 10 minutes
python3 scripts/check_words.py out/_work_<name>/script.txt out/<name>_voixseule_9x16.mp4
```

The example contains the texts only: `--plan` works right away, the other steps need your own pictures.

## What is inside

| File | Role |
|---|---|
| `SKILL.md` | The steps Claude follows |
| `references/arabic-text.md` | Writing Arabic for the screen and for the voice: numbers, ages, Latin names, direction |
| `references/custom-page.md` | Adding the Arabic timing to a video page you made yourself |
| `scripts/ar_video.py` | Text check, voice, cuts, pictures, sound, three videos |
| `scripts/ar_voice.py` | The Hamed voice and the time of each word |
| `scripts/check_words.py` | Listens again and looks for missing words |
| `scripts/qr.js` | Draws the QR code of the end card |
| `templates/teaser_ar.html` | The video's page, right to left |
| `templates/spoken.js` | The words that light up, reusable in any page |

## Good to know

- **Always have an Arabic speaker read the text and listen to it** before posting.
- `edge-tts` uses Edge's read-aloud service unofficially: check its terms before any commercial use.
- The video always lasts 20 seconds: four shots and an end card.
- Tested on Linux only.

---

*arabic-teaser · powered by [workshop-diy.org](https://workshop-diy.org) · contact@workshop-diy.org*
