# بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ

# Workshop-Diy Islamic Apps 🕌🌙

A **multilingual hub** for Workshop-Diy Islamic & Arabic apps — interactive books, prayer tools, Arabic language learning, and more.

> 🇫🇷 *Un hub multilingue pour toutes les apps islamiques et arabes de Workshop-Diy.*
>
> 🇸🇦 *مركز متعدد اللغات لجميع التطبيقات الإسلامية والعربية من Workshop-Diy.*

---

## Features

- 🎨 **12 Themes** — including Islamic, Alhambra, Iznik, Zellige, Arabesque
- 🌍 **3 Languages** — English, Francais, العربية (with full RTL support)
- 🔍 **Smart Search** — Fuzzy search across all apps
- 📂 **4 Categories** — Arabic & Islamic, Books & Learning, AI, Tools
- ⭐ **Favorites** — Star your favorite apps (saved locally)
- 🎉 **Fun Interactions** — Confetti, sound effects, jokes
- 📱 **Responsive** — Mobile-first, touch-friendly

---

## App Categories

| Category | Description |
|----------|-------------|
| 🕌 Arabic & Islamic | Quran, prayer, Arabic language, Islamic education |
| 📚 Books & Learning | Interactive trilingual Islamic book apps (al-Ghazali collection) |
| 🧠 AI | AI-powered Islamic tools |
| 🛠️ Tools | Catalogs, generators, utilities |

---

## Quick Start

Just open `index.html` in your browser. No build step. No dependencies.

---

## Update the hub

The apps are the folders next to this one, in `arabic_apps`. Four of them (`fihris`, `halqa`, `sada`, `satellites`) still have a GitHub repo of their own; `app-repos.sh` lists them.

```bash
./launcher.sh            # menu with every tool
./02_clone_all.sh        # fill repos/ with links to the app folders and clones of the other repos
./03_sync.sh             # show new and removed apps; --apply writes them to the hub
./01_build.sh --deploy   # rebuild, commit, publish the site and push
```

An app with `"hidden": true` in `apps-data.json` and `hidden:true` in `app.js` has no card. Four apps that are still empty are hidden this way: `amthal`, `arabic-keyboard`, `elarabya` and `ierab`. When one has a page, remove both to show its card.

---

## Links

- 🌐 [workshop-diy.org](https://workshop-diy.org)
- 🐙 [github.com/abourdim](https://github.com/abourdim)
- 📘 [Facebook — Workshop-DIY](https://www.facebook.com/WorkshopDIY)

---

Made with ❤️ by **Workshop-Diy**

> *"Whoever takes a path seeking knowledge, Allah makes easy for him a path to Paradise."*
> — Prophet Muhammad (Sahih Muslim)
