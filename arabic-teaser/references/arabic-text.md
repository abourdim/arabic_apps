# Writing the Arabic text

Modern Standard Arabic, simple and spoken to one young person («أنت»). Short sentences with a verb. Nobody has to be a native reader to follow.

## On the screen

- Digits for numbers (12, 40), Latin letters for product names (micro:bit, ESP32), no vowel marks except where the word would be misread (شدة on مجّاني is fine in the voice).
- Arabic punctuation: `،` `؛` `؟`. Use the same commas as the voice: they are its pauses.
- The highlight is the promise of the shot: «مجاني!», «روبوتًا؟», «ليستكشف!».
- Ages: «من سنّ 14», said «من سنّ الرابعة_عشرة». «من 14 سنة» alone can read like "14 years ago".
- Numbers agree with the noun, reversed from 3 to 10: 3 to 10 take a plural (6 أرجل، ستة محركات), 11 to 99 a singular (12 مهمة, 40 ضوءًا). The word for the number
  follows the noun's gender: مهمة (f.) → اثنتا عشرة مهمة ; محرك (m.) → ستة محركات ; رجل (f.) → ست أرجل. After a verb or preposition, اثنتي عشرة.
- Two things take the dual: «عينان متحركتان», not «عيون».
- Be exact about the project: no «حقيقي» for a robot that only exists on screen, «محاكاة» on simulated pictures, «ستكون من أوائل المختبِرين» instead of "it works".

## For the voice (Hamed)

- Plain text reads well. Add vowel marks only to a word that comes out wrong: all-vocalised text made the earlier voice slow and stiff.
- Latin names in Arabic letters, as they are said: مايكرو بِت، إي إس بي، نيو.
- Two words that run together: a comma between them separates them and stresses the first. «أنت تبرمجه» was heard as another word; «أنتَ، تُبَرمِجُه» is clear and puts the stress on "you".
- `!` and `?` change the tone, so keep them in the voice line. A sentence end inside a line costs about 0.7 s of silence, a comma about 0.3 s.
- About 5 words fit in 3 s at +15 %.

## Right to left, with Latin inside

- `dir="rtl"` on the page **body**; put `dir` on `<html>` only if nothing is positioned from its left edge (it can shift a capture sideways).
- A run of several Latin words («LiPo 2S») must be isolated (`<bdi dir="ltr">`), or its words swap places. The template does it.
- A code name ending in a sign, such as `stay_awake()`, needs U+200E after it in plain text.
- Highlights are painted from the right.

## Words used in the workshop-diy kits

| Français | English | العربية |
|---|---|---|
| atelier | workshop | ورشة |
| carnet de missions | mission book | كتاب المهام |
| mission | mission | مهمة |
| programmer | to program | برمج / يبرمج |
| carte électronique | circuit board | لوحة إلكترونية |
| capteur | sensor | حسّاس |
| moteur | motor | محرّك |
| pare-choc | bumper | مصدّ |
| gratuit | free | مجاني |
| scanne le QR code | scan the QR code | امسح الرمز |
| simulation | simulation | محاكاة |
| premiers testeurs | first testers | أوائل المختبِرين |
