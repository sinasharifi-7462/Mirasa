# Mirasa Phase 2 HTML Pitch Deck (`Phase 2/Pitch_Deck_HTML/`)

**Branch:** `main`  
**Synced Baseline:** `۱۴۰۵/۰۹/۱۲` (`2026-12-03` | FX `299,700 Toman/USD`) + **Mentor Session Revision** (`Startup Comments/`, `2026-12-19`) + **Live `Financials.xlsx` Sync** (`2026-12-20`: **`4,640.14 MT`**)  
**Aesthetic Lineage:** Minimalist HTML stage engine on a **Pure `#FFFFFF` White Background** with **`Anjoman`** typography, **large full-color top-left Mirasa mark (`mirasa-mark.svg`)** on every slide, UT/ENG university logos kept bottom-left (Mirasa removed from bottom-left), and **zero presenter names on slides 01–12** (all 6 names + roles appear exclusively on Slide 13!).

---

## 1. Folder Contents

| File | Purpose |
| :--- | :--- |
| [`MENTOR_GUIDELINES.md`](./MENTOR_GUIDELINES.md) | **Master non-regression rulebook** consolidating all 19 mentor comments, voice notes, BMC template directives, Sina's overrides, 65" TV @ 7 m optics & 12-point anti-regression gate |
| [`SLIDE_REFINEMENT_CHECKLIST.md`](./SLIDE_REFINEMENT_CHECKLIST.md) | **Interactive slide-by-slide refinement tracker** (`GLOBAL` + `SLIDE-01..13`), pre-audited metrics, animation ideas, `Financials.xlsx` rounding sync targets & copy-paste kick-start prompt |
| [`01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md`](./01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md) | Master 18-minute (**`14` Core Slides**, incl. `SLIDE-HOOK` chatter video) structure, `3:00`-per-member timeline across all 6 founders, **mentor delivery coaching notes**, explicit handoff cues naming the next speaker, and updated `4,640.14 MT` locked invariants |
| [`02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md`](./02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md) | `Anjoman` typography & BiDi system, white-mode palette, top-left full-color Mirasa mark rule, no-speaker-name chrome rule, dense-table/BMC readability exceptions, and `@media print` preview rules |
| [`SLIDE_BUILD_CHECKLIST.md`](./SLIDE_BUILD_CHECKLIST.md) | Complete 14-slide audit matrix mapping every mentor comment & user override to its verified slide |
| [`JURY_QA_CHEATSHEET.md`](./JURY_QA_CHEATSHEET.md) | Standalone skimmable Markdown (`Q1–Q8`) for probable jury Q&A challenges |
| [`PRESENTER_MONOLOGUES_AND_TRANSCRIPTS.md`](./PRESENTER_MONOLOGUES_AND_TRANSCRIPTS.md) | **NEW:** Complete Spacebar-synced tuned Persian monologues for all 14 slides (63 beats, matching each founder's voice + mentor rules) & verbatim pre-mentor demo transcripts (`Presentor Voices/` gitignored) |
| [`Mirasa_Presenters_Script_Ph2.pdf`](./Mirasa_Presenters_Script_Ph2.pdf) / [`.tex`](./Mirasa_Presenters_Script_Ph2.tex) | **NEW:** Printable UT-formatted XeLaTeX PDF booklet of all 6 presenters' Spacebar-synced monologues (14 slides, 63 beats, `18:00` min), stage cues, coaching table & locked-numbers Q&A cheat sheet |
| [`MEDIA_AND_PROMPTS_GUIDE.md`](./MEDIA_AND_PROMPTS_GUIDE.md) | **NEW:** Copy-paste prompts for generating industrial concept images & short videos + verified real YouTube reference demos (`Sandvik` & `MAQ`) |
| [`Mirasa_Pitch_Deck_Ph2.pdf`](./Mirasa_Pitch_Deck_Ph2.pdf) | Fresh **14-slide `16:9` (`960×540 pts`)** PDF preview export of the updated HTML deck |
| [`presentation/index.html`](./presentation/index.html) | Canonical **14-slide** HTML deck (`SLIDE-01` Cover + Slogan → `SLIDE-HOOK` 8s Chatter Failure Video → `SLIDE-02` Story Arc .. `SLIDE-09` Gantt Chart → `SLIDE-10` Cost Table → `SLIDE-11` Investor Deal → `SLIDE-12` 9-Block BMC → `SLIDE-13` Closing + Team) |
| [`presentation/css/style.css`](./presentation/css/style.css) | Pure `#FFFFFF` `1920×1080` stage, local `Anjoman` `@font-face` (`400–900`), Gantt/Table/BMC/Investor/Video components, top-left full-color mark, exact `13.333×7.5in` print stylesheet |
| [`presentation/js/slides-config.js`](./presentation/js/slides-config.js) | Single-source-of-truth 14-slide manifest (`MIRASA_SLIDES`: `18:00` = `6×180s`, HUD-only speaker names, tone coaching, and spoken handoffs) |
| [`presentation/js/visuals.js`](./presentation/js/visuals.js) | Live Canvas physics & charts (`Cover Wave`, `Chatter Schematic`, `Cutaway`, `2-DOF FRF Tuner`, `Market Grouped Bar`, `COGS Stacked Bar`, `7-Slice Budget Bar`, `Funding Ring Donut`, `renderAllStaticForPrint()`) |
| [`presentation/js/deck.js`](./presentation/js/deck.js) | Persian RTL stage controller (`←` Next / `→` Back), zero visible speaker badge, auto-play/pause video sync, inline jumper (`۰۱ / ۱۴`), HUD (`H`), Drawer (`B`), Timers (`R`) |
| [`presentation/assets/`](./presentation/assets/) | Sharp emblems (`logo_ut_blue.png`, `logo_eng_blue.png`, `mirasa-mark.svg`), **8s chatter breakage clip** (`videos/chatter_breakage.mp4` + poster), and **AI-generated industrial concept renders** (`images/concept_*.jpg`) |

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
- **`H`:** Toggle **Spacebar-Synced Presenter HUD** (speaker name, live 3-min slot countdown, 18:00 elapsed timer, **tone coaching**, clickable step dots, and **live per-`Space`-beat Persian monologue** + next-beat preview)
- **`M`:** Toggle HUD between focused single-beat teleprompter and full-slide script view
- **`B`:** Toggle **14-Slide Navigator Drawer**
- **`R`:** Reset timers | **`F`:** Fullscreen
- **Bottom-right counter (`۰۱ / ۱۴`):** Click slide number, type `1`–`14`, and press `Enter` to jump directly

> **Note:** Legacy PowerPoint file `Phase 2/Deliverables/Pitch_Deck/Pitch_Deck_Mirasa_Ph2.pptx` was removed per user request (`2026-12-19`). All future pitch deck updates live exclusively in `Phase 2/Pitch_Deck_HTML/`.
