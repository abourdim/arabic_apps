# 🕌 menesik

> دليل شامل ثنائي اللغة لمناسك الحج + Package Delivery Service  
> Bilingual Hajj guide (AR/FR) with Islamic design + full package delivery tracker

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Live-2d6a4f?style=flat-square&logo=github)](https://abourdim.github.io/menesik)
[![Languages](https://img.shields.io/badge/Languages-AR%20%7C%20FR%20%7C%20EN-b8860b?style=flat-square)](#)
[![License](https://img.shields.io/badge/License-MIT-1b4332?style=flat-square)](#license)

---

## 📁 Files

| File | Description |
|------|-------------|
| `index.html` | Hajj guide — bilingual AR/FR, Islamic geometric design |
| `delivery.html` | Package delivery — send, track, help & FAQ |
| `README.md` | This file |

---

## 🕌 Hajj Guide (`index.html`)

Bilingual **Arabic / French** — 8 accordion sections covering every rite in chronological order.

| # | المنسك | Le rite |
|---|--------|---------|
| ١ | الإحرام | L'Ihrâm |
| ٢ | يوم التروية — منى | Jour de Tarwiya |
| ٣ | يوم عرفة ★ | Jour d'Arafât ★ |
| ٤ | المبيت بمزدلفة | Nuit à Muzdalifa |
| ٥ | يوم النحر | Jour du Sacrifice |
| ٦ | أيام التشريق | Jours de Tashrîq |
| ٧ | طواف الوداع | Tawâf al-Wadâ' |
| ★ | الأركان والواجبات | Piliers & Obligations |

**Design:** Amiri + Cormorant Garamond · Islamic geometric grid · Green `#1b4332` & Gold `#b8860b`

---

## 📦 Package Delivery (`delivery.html`)

4-tab interface with full interactivity:

- **Send** — complete delivery form (sender, recipient, package details, speed selector, live cost estimate)
- **Track** — enter tracking number for live timeline. Try `MNS-DEMO-001` or `MNS-DEMO-002`
- **Help** — 5-step how-to guide + 4 help cards + contact section
- **FAQ** — 11 questions across 4 categories (Shipping, Tracking, Pricing, Claims)

Orders are saved in `localStorage` and appear in the Track tab's recent shipments.

---

## 🚀 Deploy to GitHub Pages

```bash
# Clone the repo
git clone https://github.com/abourdim/menesik.git
cd menesik

# Add the files and push
git add index.html delivery.html README.md
git commit -m "feat: Hajj guide AR/FR + Package delivery"
git push origin main
```

Then: **Settings → Pages → Source: `main` / `root` → Save**

Live at: **`https://abourdim.github.io/menesik`**

---

## 🎨 Design System

| Token | Value |
|-------|-------|
| Primary green | `#1b4332` |
| Gold accent | `#b8860b` |
| Parchment bg | `#faf6ec` |
| Heading font | Amiri (Arabic), Cormorant Garamond (French) |
| Body font | Noto Naskh Arabic / Inter |
| Pattern | Islamic geometric grid (CSS repeating gradients) |

---

## 📺 Source

The Hajj guide content is based on the following video:

> **مناسك الحج بالترتيب والتفصيل كاملة مفيدة ومختصرة**  
> [https://www.youtube.com/watch?v=kw3UHpoJzuQ](https://www.youtube.com/watch?v=kw3UHpoJzuQ)

All credit for the religious content goes to the original author. This project presents it in a bilingual AR/FR web format for accessibility.

---

## 🤲 دعاء

> تقبّل الله منكم وأتمنى لكم حجاً مبروراً وذنباً مغفوراً وسعياً مشكوراً

---

## License

MIT © [abourdim](https://github.com/abourdim)
