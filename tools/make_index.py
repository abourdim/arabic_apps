#!/usr/bin/env python3
"""Write index.html, the home page of the site, from tools/site_folders.txt and the title of each app."""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GROUPS = {
    "apps": "Apps · Applications · تطبيقات",
    "ghazali": "Books of Mohammed al-Ghazali · Livres de Mohammed al-Ghazali · كتب محمد الغزالي",
    "massiri": "Books of Abdelwahab al-Massiri · Livres d'Abdelwahab al-Massiri · كتب عبد الوهاب المسيري",
}


def title(folder):
    page = ROOT / folder / "index.html"
    if page.exists():
        found = re.search(r"<title>(.*?)</title>", page.read_text(errors="ignore"), re.S)
        if found:
            return html.unescape(found[1]).strip()
    return folder


def group(folder):
    if re.match(r"\d+-", folder) or folder == "rihlati-fikriyah":
        return "massiri"
    readme = ROOT / folder / "README.md"
    if readme.exists() and "ghazali" in readme.read_text(errors="ignore").lower() and folder not in ("android-catalog", "apps-islamic"):
        return "ghazali"
    return "apps"


lists = {key: [] for key in GROUPS}
for folder in (ROOT / "tools/site_folders.txt").read_text().split():
    # arabic-tts has no index.html, only its own page
    link = f"{folder}/" if (ROOT / folder / "index.html").exists() else f"{folder}/msa_tts_frontend.html"
    lists[group(folder)].append(f'<li><a href="{link}"><b dir="auto">{html.escape(title(folder))}</b><span>{folder}</span></a></li>')

sections = "\n".join(f"<h2>{GROUPS[key]} ({len(items)})</h2>\n<ul>\n" + "\n".join(items) + "\n</ul>" for key, items in lists.items())
(ROOT / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arabic apps · workshop-diy.org</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0 auto;max-width:1100px;padding:28px 20px 60px;font:17px/1.5 system-ui,"Noto Sans Arabic",sans-serif;background:#f6f4ee;color:#22211d}}
h1{{font-size:34px;margin:0 0 4px}}h2{{font-size:21px;margin:36px 0 12px}}p{{margin:0}}
input{{width:100%;margin-top:20px;padding:12px 16px;font:inherit;border:2px solid #22211d;border-radius:12px;background:#fff}}
ul{{list-style:none;margin:0;padding:0;display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(290px,1fr))}}
a{{color:inherit}}li a{{display:block;height:100%;padding:12px 16px;background:#fff;border:1px solid #d8d3c4;border-radius:12px;text-decoration:none}}
li a:hover,li a:focus{{border-color:#0b6b50;outline:none;box-shadow:0 0 0 2px #0b6b5033}}
b{{display:block}}span{{font-size:14px;color:#5f5c52;overflow-wrap:anywhere}}
</style></head><body>
<h1>Arabic apps · تطبيقات عربية</h1>
<p>Arabic and Islamic apps, books and tools from <a href="https://workshop-diy.org">workshop-diy.org</a>. <a href="https://github.com/abourdim/arabic_apps">GitHub</a></p>
<input id="q" type="search" placeholder="Search · Chercher · بحث" aria-label="Search" dir="auto">
{sections}
<script>
document.getElementById('q').addEventListener('input', e => {{
  const words = e.target.value.toLowerCase().split(/\\s+/);
  document.querySelectorAll('li').forEach(li => li.hidden = !words.every(w => li.textContent.toLowerCase().includes(w)));
}});
</script>
</body></html>
""")
print({key: len(items) for key, items in lists.items()})
