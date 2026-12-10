# Mirasa Phase 2 HTML Pitch Deck (`Phase 2/Pitch_Deck_HTML/`)

**Branch:** `feat/pitch-deck-html` *(isolated parallel workstream; `Phase 2/README.md` will be updated upon merging into `main`)*  
**Synced Baseline:** `۱۴۰۵/۰۹/۱۲` (`2026-12-03` | FX `299,700 Toman/USD`) & `۱۴۰۵/۰۹/۱۷` (`OpEx` & presentation pacing review)  
**Aesthetic Lineage:** Minimalist HTML stage engine adapted from [`AmiraliNotFound/srs_presentation`](https://github.com/AmiraliNotFound/srs_presentation) on a **Pure `#FFFFFF` White Background** per UT [`Pamphlet.pdf` §14-2](../../00_Guidelines%20&%20References/UT_ENGINEERING_PAMPHLET_GUIDELINES.md).

---

## 1. Folder Contents

| File | Purpose |
| :--- | :--- |
| [`01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md`](./01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md) | Master 18-minute (`12` Core + `8` Backup) structure, exact `3:00`-per-member timeline across all 6 founders, detailed spoken guide, transparency disclosures, handoff cues, and Q&A defense map |
| [`02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md`](./02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md) | Rock-solid white-mode visual invariants, brand/Okabe-Ito palette, `>= 27px` (`20pt`) typography & BiDi rules, 7 layout archetypes, per-slide blueprint (`01–12` & `B1–B8`), and PDF print checklist |
| [`template/index.html`](./template/index.html) | Interactive general HTML template demonstrating Cover, Split-Visual + Swap, Buying Triad, Booktabs Matrix, Gate Timeline, Closing, and Backup (`B5`) archetypes |
| [`template/css/theme.css`](./template/css/theme.css) | Pure `#FFFFFF` `1920×1080` responsive stage, Booktabs tables, subtle corner chrome, Presenter HUD, Backup Drawer, and `16:9` Print-to-PDF stylesheet |
| [`template/js/deck.js`](./template/js/deck.js) | Keyboard/click stepper, stage scaler, slot/global countdown timers, direct slide jumper, and cursor auto-hide controller |

---

## 2. Previewing the Template Locally

Run a lightweight static server from the repository root (`Startup Project/`):

```powershell
python -m http.server 8080
```

Then open: `http://localhost:8080/Phase%202/Pitch_Deck_HTML/template/index.html`

### Presenter Controls
- **`Space` / `→` / `PageDown` / Click:** Reveal next `.step` or advance to next slide
- **`←` / `PageUp` / `Backspace`:** Step back or go to previous slide
- **`H`:** Toggle **Presenter HUD** (live slot countdown with 30s amber warning, 18:00 elapsed timer, and `data-speaker-notes`)
- **`B`:** Open **Slide & Q&A Backup Navigator** (`01–12`, `B1–B8`)
- **`R`:** Reset timers
- **`F`:** Toggle fullscreen
- **Bottom-right slide number:** Click, type slide number or `B5`, and press `Enter` to jump directly
