# Mirasa Phase 2 HTML Pitch Deck (`Phase 2/Pitch_Deck_HTML/`)

**Branch:** `feat/pitch-deck-html` *(isolated parallel workstream; `Phase 2/README.md` will be updated upon merging into `main`)*  
**Synced Baseline:** `۱۴۰۵/۰۹/۱۲` (`2026-12-03` | FX `299,700 Toman/USD`) & `۱۴۰۵/۰۹/۱۷` (`OpEx` & presentation pacing review)  
**Aesthetic Lineage:** Minimalist HTML stage engine modeled after `#Presentations/#Ours` (`AmiraliNotFound/srs_presentation`) on a **Pure `#FFFFFF` White Background** per UT [`Pamphlet.pdf` §14-2](../../00_Guidelines%20&%20References/UT_ENGINEERING_PAMPHLET_GUIDELINES.md).

---

## 1. Folder Contents

| File | Purpose |
| :--- | :--- |
| [`01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md`](./01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md) | Master 18-minute (`12` Core + `8` Backup) structure, exact `3:00`-per-member timeline across all 6 founders, detailed spoken guide, transparency disclosures, handoff cues, and Q&A defense map |
| [`02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md`](./02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md) | Complete typography & BiDi system, white-mode color palette & contrast matrix, exact `#Ours` corner logo & `Presenter • XX / 20` footer spec, dynamic coding rules, and 20-slide blueprint |
| [`SLIDE_TRACKER.md`](./SLIDE_TRACKER.md) | Slide-by-slide build status matrix (`4/12` core slides custom-built; `16/20` auto-generated architectural placeholders active) |
| [`presentation/index.html`](./presentation/index.html) | Canonical 20-slide HTML presentation entry point (`SLIDE-01` Live Damping Wave Cover, `SLIDE-02` Dynamic Agenda, `SLIDE-04` Interactive 2-DOF FRF Tuner, `SLIDE-12` Closing + auto-generated placeholders) |
| [`presentation/css/style.css`](./presentation/css/style.css) | Pure `#FFFFFF` `1920×1080` responsive stage, corner logo/footer fade rules, placeholder frames, Presenter HUD, Backup Drawer, and `16:9` Print-to-PDF rules |
| [`presentation/js/slides-config.js`](./presentation/js/slides-config.js) | Single-source-of-truth 20-slide manifest (`MIRASA_SLIDES`: timelines, speakers, sources, bullets, and `data-speaker-notes`) |
| [`presentation/js/visuals.js`](./presentation/js/visuals.js) | Live dynamic Canvas physics (`SLIDE-01` Damping Wave, `SLIDE-02` Manifest Agenda, `SLIDE-04` 2-DOF `Sims 2007` FRF & `M16×1.5` Preload Tuner) |
| [`presentation/js/deck.js`](./presentation/js/deck.js) | `#Ours`-aligned stage controller: auto-placeholder builder, inline `#slide-num-input` jump, footer/logo hiding & fadeout, HUD (`H`), Drawer (`B`), timers (`R`) |
| [`presentation/assets/images/`](./presentation/assets/images/) | Transparent institutional emblems (`logo_ut_blue.png`, `logo_eng_blue.png`); Mirasa brand logo linked directly from SSOT `Shared Assets/mirasa-logo.svg` |

---

## 2. Previewing Locally

Start a static HTTP server from the repository root (`Startup Project/`):

```powershell
python -m http.server 8080
```

Open: `http://localhost:8080/Phase%202/Pitch_Deck_HTML/presentation/index.html`

### Presenter Controls
- **`Space` / `→` / `PageDown` / Click:** Reveal next `.step` or advance slide
- **`←` / `PageUp` / `Backspace`:** Step back or go to previous slide
- **`H`:** Toggle **Presenter HUD** (live slot countdown with 30s amber warning, 18:00 elapsed timer, and spoken notes)
- **`B`:** Toggle **20-Slide & Q&A Backup Navigator** (`01–12`, `B1–B8`)
- **`R`:** Reset timers | **`F`:** Fullscreen
- **Bottom-right counter (`S. Sharifi • 01 / 20`):** Click slide number, type `1`–`20` or `B1`–`B8`, and press `Enter` to jump directly
