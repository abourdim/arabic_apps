# Arabic timing in a hand-made video page

Reference: `tools/promo_video/` in https://github.com/abourdim/microbit_robots/tree/main/4wd_microbit_robot_1s (the NEO video, `video.html`). The page has its own animation and a
`renderFrame(t)`; French and English keep fixed cuts, Arabic follows the voice.

1. Make the word times: write the json with the same texts (pictures are not needed) and run `ar_video.py … --plan`. It prints the cuts and each word's time;
   the sound lines are in `_work_<name>/vo/ar_<name>_<k>.wav`.
2. Load `templates/spoken.js` in the page and draw the caption with it:
   `caption.innerHTML = Spoken.lines(['40 ضوءًا،', '*وعينان متحركتان!*'], WORDS[k], t - CUTS[k]).join('<br>')`
3. Start the action from words, not from seconds: `const u = v - WORDS[2][2][0]` starts the bumpers on the third word of the third line.
   If the animation has a fixed length, stretch its clock to the shot: `u = v / shotLength * oldLength`.
4. Add energy on the same clock: `Spoken.pulse(t)` (beat), `Spoken.punch(v)` and `Spoken.sway(k, v)` (at each cut).
5. Mix with a copy of the kit's `mixvo.py` whose `CUTS` and `LEAD` lines hold the new values (`ar_video.py` does this: copy from it).
6. Check that the other languages still draw the same pictures: capture a few frames before and after, and compare them.

Keep the spoken words visible in grey before they are said: an empty first frame makes a bad thumbnail, and people who watch without sound need the text.
