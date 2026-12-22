# 🕌 menesik

> دليل شامل متعدد اللغات لمناسك الحج والعمرة  
> Guide multilingue complet du Hajj & Umrah · AR · FR · EN

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Live-1b4332?style=flat-square&logo=github)](https://abourdim.github.io/arabic_apps/menesik)
[![Languages](https://img.shields.io/badge/Languages-AR%20%7C%20FR%20%7C%20EN-b8860b?style=flat-square)](#)
[![PWA](https://img.shields.io/badge/PWA-Offline%20Ready-2d6a4f?style=flat-square)](#)
[![License](https://img.shields.io/badge/License-MIT-122b22?style=flat-square)](#license)

---

## 📁 Pages

| File | Description |
|------|-------------|
| `index.html` | Hajj guide — bilingual AR/FR/EN, full Islamic design |
| `umrah.html` | Umrah guide — 4 rites step-by-step, Hajj vs Umrah comparison |
| `checklist.html` | Interactive Hajj checklist — 30+ items, localStorage progress, celebration |
| `dua.html` | Dua collection — Arabic + transliteration + EN/FR meaning, copy button |
| `manifest.json` | PWA manifest — installable on mobile & desktop |
| `sw.js` | Service worker — full offline support |
| `README.md` | This file |

---

## ✨ Features

### 🕌 All Pages
- 🌙 **Dark mode** — toggle persisted in localStorage, respects system preference
- 📱 **Mobile bottom nav** — 5-tab navigation bar
- 🖨️ **Print / PDF** — clean print stylesheet on every page
- 📲 **PWA** — installable, works fully offline after first visit
- 🔗 **Cross-page navigation** — consistent topbar linking all 4 pages

### 📖 `index.html` — Hajj Guide
- ✨ Animated gold particles on hero canvas
- 🌟 Islamic 8-point star geometry background (CSS SVG)
- 📊 Reading progress bar (gold gradient, top of page)
- 🗺️ Fixed sidebar timeline — 8 rites, dots turn green as you scroll
- 🔍 **Live search** — filters sections across Arabic, French, and English text
- 📺 YouTube source card with thumbnail and play button
- 🔼 Floating mini-nav (scroll-to-top + print)

### 🌙 `umrah.html` — Umrah Guide
- 4 rites with step-by-step bilingual cards (AR + FR/EN)
- Scroll-reveal animations per step
- Hajj vs Umrah comparison table

### ✅ `checklist.html` — Hajj Checklist
- 30+ items across 5 categories
- Check/uncheck with localStorage persistence
- Progress bar with percentage
- 🎉 Celebration overlay when all items are checked
- Reset button

### 🤲 `dua.html` — Dua Collection
- 10 duas across 6 occasions (Ihrâm, Tawâf, Arafât, Sa'î, Farewell…)
- Arabic text + transliteration + English meaning
- 🔍 Live search across all duas
- 📋 One-click copy button per dua
- Scroll-reveal card animations

---

## 📺 Source

> **مناسك الحج بالترتيب والتفصيل كاملة مفيدة ومختصرة**  
> [https://www.youtube.com/watch?v=kw3UHpoJzuQ](https://www.youtube.com/watch?v=kw3UHpoJzuQ)

All credit for religious content belongs to the original author.

---

## 🚀 Deploy

```bash
git clone https://github.com/abourdim/arabic_apps.git
cd arabic_apps/menesik
git add .
git commit -m "feat: full menesik suite"
git push origin main
```

**Settings → Pages → Source: `main` / `root` → Save**

| Page | URL |
|------|-----|
| Hajj guide | `https://abourdim.github.io/arabic_apps/menesik/` |
| Umrah guide | `https://abourdim.github.io/arabic_apps/menesik/umrah.html` |
| Checklist | `https://abourdim.github.io/arabic_apps/menesik/checklist.html` |
| Duas | `https://abourdim.github.io/arabic_apps/menesik/dua.html` |

---

## 🎨 Design System

| Token | Value |
|-------|-------|
| Primary green | `#1b4332` |
| Dark green | `#122b22` |
| Gold | `#b8860b` |
| Light gold | `#d4a843` |
| Parchment | `#faf6ec` |
| Arabic heading | Amiri |
| French/EN heading | Cormorant Garamond |
| Body | Noto Naskh Arabic / Inter |
| Pattern | SVG Islamic 8-point star grid |

---

## 🤲 دعاء

> تقبّل الله منكم وأتمنى لكم حجاً مبروراً وذنباً مغفوراً وسعياً مشكوراً  
> *May Allah accept your Hajj, forgive your sins and reward your efforts.*

---

MIT © [abourdim](https://github.com/abourdim) · 2026
