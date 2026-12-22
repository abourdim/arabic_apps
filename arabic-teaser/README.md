<img src="assets/logo_wdiy.svg" alt="workshop-diy" height="80">

# arabic-teaser — des vidéos en arabe qui parlent, bougent et n'oublient rien

**powered by [workshop-diy.org](https://workshop-diy.org)**

Français · [English](README-en.md)

Un skill pour [Claude Code](https://claude.com/claude-code). Avec quatre images et cinq phrases, il fabrique un teaser vertical de 20 secondes en arabe : une voix d'homme vivante lit **chaque mot de l'écran**, chaque mot s'allume quand il est prononcé, et les plans changent en rythme.

![Essai sur le robot hexapode : premier et dernier mot de chaque plan](assets/example.jpg)

*En haut : le premier mot de chaque plan est prononcé. En bas : le dernier. Images : [robot hexapode](https://github.com/abourdim/hexapod-robot).*

Première vidéo faite avec cette recette : [Robot NEO micro:bit, en arabe](https://abourdim.github.io/microbit_robots/4wd_microbit_robot_1s/docs/teaser/teaser-ar.html).

## D'où vient cet outil

Le premier teaser NEO en arabe était une traduction posée sur la vidéo française. Le verdict a été court : *« il dort, et il ne lit pas tout le texte »*. En regardant de près, il y avait quatre problèmes différents :

- la voix sautait des mots affichés à l'écran (l'âge, « scanne le code ») ;
- elle mettait 2,6 à 3,5 secondes pour des phrases de 4 ou 5 mots ;
- elle collait « micro:bit » et « robot » en un seul mot confus ;
- les plans gardaient la durée des phrases françaises.

Chaque choix ci-dessous répond à l'un d'eux.

## Les choix importants

### 1. La voix doit lire tout l'écran, et l'outil l'impose
Une règle écrite s'oublie : celle-ci est donc une vérification. Le script compte les mots de l'écran et ceux de la voix, ligne par ligne. S'ils ne correspondent pas, il affiche les deux listes et **refuse de fabriquer la vidéo**. Seule une adresse web peut rester muette.

*Le prix à payer :* le texte doit être court. Impossible de cacher une longue légende sous une voix brève.

### 2. C'est la voix qui fixe la durée des plans
D'habitude, on découpe les images et la voix doit s'y glisser. Ici, la voix est enregistrée d'abord, avec l'instant exact de chaque mot, puis les coupes sont placées. Pas de temps mort, pas de phrase coupée. Si le texte ne tient pas en 20 secondes, l'outil dit de combien il dépasse, avant de dessiner quoi que ce soit.

### 3. Chaque coupe tombe sur un temps de la musique
La musique est à 120 battements par minute, soit un temps toutes les demi-secondes. Chaque plan s'arrête au premier temps qui suit sa phrase. L'oreille entend un rythme, même si les plans n'ont pas la même durée.

### 4. Les mots s'allument un par un
Ils attendent en gris, deviennent noirs avec un petit saut quand ils sont prononcés, et les mots-clés se peignent en jaune, de droite à gauche.

*Pourquoi en gris et pas cachés ?* Une première image vide donne une mauvaise miniature, et beaucoup de gens regardent sans le son : ils doivent pouvoir lire en avance.

### 5. La voix Hamed, un peu accélérée
L'ancienne voix hors ligne (Piper « Kareem ») était lente et avalait les noms latins. Hamed (Microsoft) est plus naturelle ; elle est réglée à +15 % de vitesse, un peu plus aiguë.

*Le prix à payer :* les phrases passent par un service en ligne. Le skill demande donc ton accord avant de les envoyer.

### 6. Écrire comme on dit, afficher comme on lit
« 12 » à l'écran, ce sont deux mots dans la voix. Un tiret bas les réunit : `اثنتا_عشرة` allume « 12 ». Même chose pour `مايكرو_بِت` et « micro:bit ». L'écran reste lisible, la voix reste juste, et les deux restent synchronisés.

### 7. Presque pas de voyelles
Le texte entièrement vocalisé rendait l'ancienne voix raide. Seul un mot mal prononcé reçoit des voyelles, ou une virgule pour le séparer du suivant. «أنت تبرمجه» était mal compris ; «أنتَ، تُبَرمِجُه» est clair, et insiste sur « c'est **toi** qui le programmes ».

### 8. Une machine réécoute, sur ton ordinateur
Claude n'entend pas. Un logiciel de reconnaissance vocale, hors ligne, retransforme donc la vidéo finie en texte et la compare au script.

*Sa limite :* il écorche des mots pourtant bien dits. Il trouve les mots oubliés, il ne juge pas le ton. Une personne doit toujours écouter.

### 9. Ce sont les mots qui déclenchent l'action
Les pare-chocs clignotent sur « il sent les chocs », la caméra saute sur les yeux à « deux yeux ». Un mouvement sans raison fatigue ; un mouvement qui montre le mot prononcé l'explique.

### 10. Rien de faux
Le mot « vrai » a été retiré du teaser NEO, parce qu'aucun robot n'était encore fabriqué. Les images simulées portent la mention « محاكاة » (simulation).

### 11. Le même fichier que le kit atelier
Le skill lit le `teaser.json` de [skill-kit-atelier](https://github.com/abourdim/skill-kit-atelier) et réutilise sa musique, son mixage et son logo. Pour un kit existant, il suffit d'adapter les phrases en arabe.

## Installer

```
git clone https://github.com/abourdim/skill-kit-atelier ~/.claude/skills/skill-kit-atelier
git clone https://github.com/abourdim/arabic_apps.git
cp -r arabic_apps/arabic-teaser ~/.claude/skills/
python3 -m venv ~/.local/share/arabic-teaser/venv
~/.local/share/arabic-teaser/venv/bin/pip install "edge-tts>=7.2"
python3 ~/.claude/skills/arabic-teaser/scripts/ar_video.py --check
```

Il faut aussi Chrome, Node 22 ou plus avec npm, ffmpeg, et Python 3 avec `numpy`, `scipy` et `Pillow`. Pour la réécoute (facultative, environ 870 Mo) :

```
python3 -m venv ~/.local/share/whisper-check
~/.local/share/whisper-check/bin/pip install faster-whisper
```

Ensuite, dans Claude Code : « Fais le teaser en arabe de ce projet ».

## L'utiliser sans Claude

```
python3 scripts/ar_video.py examples/teaser_enfants_ar.json out --plan     # la voix et les coupes, quelques secondes
python3 scripts/ar_video.py mon_teaser.json out --stills                   # dix images sur une planche
python3 scripts/ar_video.py mon_teaser.json out                            # les trois vidéos, environ 10 minutes
python3 scripts/check_words.py out/_work_<nom>/script.txt out/<nom>_voixseule_9x16.mp4
```

L'exemple ne contient que les textes : `--plan` marche tout de suite, les autres étapes demandent tes propres images.

## Contenu

| Fichier | Rôle |
|---|---|
| `SKILL.md` | Les étapes que suit Claude |
| `references/arabic-text.md` | Écrire l'arabe pour l'écran et pour la voix : nombres, âges, noms latins, sens d'écriture |
| `references/custom-page.md` | Ajouter le rythme arabe à une page vidéo faite à la main |
| `scripts/ar_video.py` | Vérification du texte, voix, coupes, images, son, trois vidéos |
| `scripts/ar_voice.py` | La voix Hamed et l'instant de chaque mot |
| `scripts/check_words.py` | Réécoute et cherche les mots oubliés |
| `scripts/qr.js` | Dessine le QR code de la carte de fin |
| `templates/teaser_ar.html` | La page de la vidéo, de droite à gauche |
| `templates/spoken.js` | Les mots qui s'allument, réutilisables dans n'importe quelle page |

## Bon à savoir

- **Fais toujours relire et écouter par une personne arabophone** avant de publier.
- `edge-tts` utilise de façon non officielle la lecture à voix haute d'Edge : vérifie les conditions avant un usage commercial.
- La vidéo dure toujours 20 secondes : quatre plans et une carte de fin.
- Testé sous Linux seulement.

---

*arabic-teaser · powered by [workshop-diy.org](https://workshop-diy.org) · contact@workshop-diy.org*
