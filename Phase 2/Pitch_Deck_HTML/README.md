# Mirasa Phase 2 HTML Pitch Deck (`Phase 2/Pitch_Deck_HTML/`)

**Branch:** `main` *(merged from `feat/pitch-deck-html`; indexed in [`../README.md`](../README.md))*  
**Synced Baseline:** `۱۴۰۵/۰۹/۱۲` (`2026-12-03` | FX `299,700 Toman/USD`) & `۱۴۰۵/۰۹/۱۷` (`OpEx` & presentation pacing review)  
**Aesthetic Lineage:** Minimalist HTML stage engine modeled after `#Presentations/#Ours` (`AmiraliNotFound/srs_presentation`) on a **Pure `#FFFFFF` White Background** with **`Anjoman`** typography and **`>= 32px` (`65"` TV @ `7 m`)** optical readability.

---

## 1. Folder Contents

| File | Purpose |
| :--- | :--- |
| [`01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md`](./01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md) | Master 18-minute (`12` Core Slides) structure, `3:00`-per-member timeline across all 6 founders, detailed spoken guide, transparency disclosures, and handoff cues |
| [`02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md`](./02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md) | `Anjoman` typography & BiDi system, white-mode color palette & contrast matrix, sharp corner logo & Persian footer rules, dynamic coding rules |
| [`SLIDE_BUILD_CHECKLIST.md`](./SLIDE_BUILD_CHECKLIST.md) | **Master cross-chat handoff checklist** (`4/12` built; `8/12` placeholders) with copy-paste resume prompt and per-slide build/verification gates |
| [`JURY_QA_CHEATSHEET.md`](./JURY_QA_CHEATSHEET.md) | Standalone skimmable Markdown (`Q1–Q8`) for probable jury Q&A challenges (no backup slides cluttering the deck) |
| [`Mirasa_Pitch_Deck_Ph2.pdf`](./Mirasa_Pitch_Deck_Ph2.pdf) | 12-slide 16:9 PDF export of the HTML deck (`216 DPI`, all progressive steps revealed; bundled into `Deliverables_RAR/Startup_Sharifi_Ph2.rar`) |
| [`presentation/index.html`](./presentation/index.html) | Canonical 12-slide HTML deck (`SLIDE-01` Live Damping Wave Cover, `SLIDE-02` Dynamic Agenda, `SLIDE-04` Interactive 2-DOF FRF Tuner, `SLIDE-12` Closing + auto-placeholders) |
| [`presentation/css/style.css`](./presentation/css/style.css) | Pure `#FFFFFF` `1920×1080` stage, local `Anjoman` `@font-face` (`400–900`), `>= 32px` 65"@7m scale, sharp brand-color logos, Persian footer, Presenter HUD, `16:9` Print-to-PDF |
| [`presentation/js/slides-config.js`](./presentation/js/slides-config.js) | Single-source-of-truth 12-slide manifest (`MIRASA_SLIDES`: timelines, Persian footer names, bullets, and HUD notes) |
| [`presentation/js/visuals.js`](./presentation/js/visuals.js) | Live Canvas physics (`SLIDE-01` Damping Wave, `SLIDE-02` Manifest Agenda, `SLIDE-04` 2-DOF `Sims 2007` FRF & `M16×1.5` Preload Tuner) |
| [`presentation/js/deck.js`](./presentation/js/deck.js) | Persian RTL stage controller (`←` Next / `→` Back), auto-placeholder builder, inline slide jumper (`01 / 12`), HUD (`H`), Drawer (`B`), Timers (`R`) |
| [`presentation/assets/images/`](./presentation/assets/images/) | Sharp emblems: `logo_ut_blue.png`, `logo_eng_blue.png`, and tight-cropped mark-only `mirasa-mark.svg` (without text) |

---

## 2. Previewing Locally

Start a static HTTP server from the repository root (`Startup Project/`):

```powershell
python -m http.server 8080
```

Open: `http://localhost:8080/Phase%202/Pitch_Deck_HTML/presentation/index.html`

### Presenter Controls (Persian RTL)
- **`←` (`ArrowLeft`) / `Space` / `PageDown` / Click:** Reveal next `.step` or advance slide
- **`→` (`ArrowRight`) / `PageUp` / `Backspace`:** Step back or go to previous slide
- **`H`:** Toggle **Presenter HUD** (live 3-min slot countdown, 18:00 elapsed timer, and spoken notes)
- **`B`:** Toggle **12-Slide Navigator Drawer**
- **`R`:** Reset timers | **`F`:** Fullscreen
- **Bottom-right counter (`س. شریفی • 01 / 12`):** Click slide number, type `1`–`12`, and press `Enter` to jump directly
