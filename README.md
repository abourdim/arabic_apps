# arabic_apps

Arabic and Islamic apps, books and tools from [workshop-diy.org](https://workshop-diy.org), gathered in one repo.

**Open the apps: https://abourdim.github.io/arabic_apps/**

Each folder was a repo of its own until December 2026 and keeps its old name and its full history. `tools/old_tags.tsv` lists the version tags of the old repos with their commits, for example to run `git checkout <commit>`. The branch `hajj-guide-v1.0` holds an early version of `hajj-guide` that is not part of `main`. An app that was at `https://abourdim.github.io/<name>/` is now at `https://abourdim.github.io/arabic_apps/<name>/`.

| Folders | What they hold |
|---|---|
| `56-…` to `121-…`, `rihlati-fikriyah`, `koutoub-massiri-fr` | Books of Abdelwahab al-Massiri: French translations, sources and web apps |
| `al-ghazali-library` and the folders of its books | Interactive apps in Arabic, English and French, based on the books of Mohammed al-Ghazali |
| The others | Apps for prayer, Hajj, Ramadan, history and children, and tools for the Arabic language |

## Publish the web pages

The site is served from the `gh-pages` branch. After a change on `main`:

```bash
python3 tools/make_index.py       # only when an app is added or renamed; commit the new index.html
./tools/publish_site.sh
git push origin main gh-pages
```

`tools/site_folders.txt` lists the folders that are on the site. `tools/not_on_site.txt` lists large source files that are only in the repo, because a GitHub Pages site can hold 1 GB.
