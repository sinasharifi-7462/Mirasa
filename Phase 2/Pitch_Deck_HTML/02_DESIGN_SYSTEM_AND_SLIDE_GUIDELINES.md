# Mirasa (میراسا) — Minimalist White-Background HTML Design System & Slide Guidelines

**Design Lineage:** Adapted from [`AmiraliNotFound/srs_presentation`](https://github.com/AmiraliNotFound/srs_presentation) minimalist stage engine (`Zero Chrome`, `Spoken Script in HUD Only`, `One Visual Idea Per Screen`, `65-Inch TV / 6-Meter Readability`, `Frame-Accurate Step Reveals`), inverted from pure `#000000` dark mode to **Pure `#FFFFFF` White Mode** per University of Tehran [`Pamphlet.pdf` §14-2](../../00_Guidelines%20&%20References/UT_ENGINEERING_PAMPHLET_GUIDELINES.md) and [`Phase 2/Pitch_Deck_Prep/README.md`](../Pitch_Deck_Prep/README.md).

---

## 1. The 5 Non-Negotiable Visual Invariants

1. **Pure White `#FFFFFF` Canvas & Zero Decorative Clutter:**
   - Every viewport, stage, slide, and embedded chart background is strictly **`#FFFFFF`**.
   - **Forbidden:** Dark backgrounds, gradient backdrops, stock photos behind text, heavy drop shadows, pill-badge clouds, or recurring top header banners/horizontal divider bars across the whole screen.
   - **Whitespace Budget:** At least **`40%`** of every 16:9 canvas must remain open white space. Let typography, alignment, and one crisp visual anchor carry the slide.
2. **Spoken Narrative Lives in `data-speaker-notes` ONLY:**
   - Never put explanatory paragraphs, long bullet sentences, or speaker reminders onto the visible slide canvas.
   - All spoken scripts, handoff cues, and transparency reminders live inside `<section data-speaker-notes="...">`, displayed exclusively in the **Presenter HUD** (toggled via `H`).
3. **Rule of 6 & Scannability (`Pamphlet.pdf` §14-2):**
   - Core slides (`01–12`) carry **at most 6 lines/bullets**, each **≤ 6 words** (or compact tabular cell equivalents).
   - Bold only the decisive numbers or terms (`font-weight: 700`) and color-highlight the single core metric per bullet so a judge's eye lands on it in under 1 second.
4. **One Visual Anchor Per Screen (Progressive `.step` Reveals):**
   - Never stack two unrelated charts or two dense tables on one slide.
   - Use **progressive `.step` reveals** (`Space` / `ArrowRight`) so bullets, triad columns, or timeline gates appear smoothly in sync with the speaker's voice instead of dumping a wall of text on slide entry.
5. **65-Inch TV / 6-Meter Readability (`>= 20 pt` Floor):**
   - In a `1920×1080` logical 16:9 stage (`13.333 × 7.500 in` equivalent at `144 px/in`), **`20 pt` equals `26.7 px` -> strict floor `27 px` (`--fs-min: 27px`)** for all body text, list items, and table cells.
   - The **only** element permitted below `27 px` is the `[Source: ...]` micro-caption pinned at bottom-center (`15 px`, `~11 pt`).

---

## 2. White-Mode Color System (Mirasa Brand + Okabe-Ito Accessible)

Derived directly from [`Shared Assets/mirasa-logo.svg`](../../Shared%20Assets/mirasa-logo.svg) (`#202B32` slate, `#468BB9` wave blue, `#D98A36` tungsten amber) paired with [`CHART_DATASETS_AND_SPECS.md`](../Pitch_Deck_Prep/CHART_DATASETS_AND_SPECS.md) (`#005A9C` solid blue vs. `#D55E00` dashed vermilion):

| Token | Hex | CSS Variable | Intended Role |
| :--- | :--- | :--- | :--- |
| **Pure Canvas** | `#FFFFFF` | `--bg-canvas` | Main viewport, slide stage, chart surface |
| **Subtle Surface** | `#F7F9FA` | `--bg-subtle` | Ultra-light tint for highlighted table column (`Mirasa`) or subtle diagram card |
| **Highlight Tint** | `#F2F7FB` | `--bg-accent-soft` | Active `Mirasa` column / key KPI box (`1px` border `#D6E6F2`, zero shadow) |
| **Primary Ink** | `#202B32` | `--ink-primary` | Slide titles, primary bullets, table headers, wordmark |
| **Secondary Ink** | `#4A5A64` | `--ink-secondary` | Subtitles, secondary labels, table body text |
| **Muted Ink** | `#7A8A94` | `--ink-muted` | `[Source: ...]` caption, subtle slide counter, inactive steps |
| **Hairline Border** | `#DDE4E8` | `--border-hairline` | Booktabs horizontal rules, clean card dividers (`1px–1.5px`) |
| **Engineering Blue** | `#005A9C` | `--accent-blue` | Mirasa solution metrics, solid curve / primary bar highlight |
| **Logo Wave Blue** | `#468BB9` | `--brand-blue` | Subtle structural accent bars, timeline active connectors |
| **Tungsten Amber / Alert** | `#D55E00` | `--accent-amber` | Chatter / uncontrolled baseline, import burden, Gate warning |
| **Logo Core Gold** | `#D98A36` | `--brand-gold` | Tungsten core / secondary numeric emphasis |
| **Verified / Safe Green** | `#1F7A4C` | `--accent-green` | Pass / safe threshold (`SF >= 1.5`, cost-down `-47.5%`, Gate Pass) |

> **Contrast Rule:** Never use light yellow (`#FFB703`) or pale cyan (`#58C4DD`) for text on `#FFFFFF`. On white backgrounds, always use high-contrast `#005A9C`, `#D55E00`, `#1F7A4C`, or `#202B32` (minimum WCAG AA `>= 4.5:1`).

---

## 3. Typography & BiDi (`RTL` + `LTR`) Engineering

| Role | Font Family Stack | Size (`1920×1080` Stage) | Approx. Print `pt` | Weight & Tracking |
| :--- | :--- | :---: | :---: | :--- |
| **Cover Hero Title** | `'Vazirmatn', 'Sahel', 'B Roya', sans-serif` | `64 px` | `48 pt` | `800`, `line-height: 1.25` |
| **Slide Title** | `'Vazirmatn', 'Sahel', 'B Roya', sans-serif` | `48–54 px` | `36–40 pt` | `700`, `line-height: 1.25` |
| **Section / Card Heading** | `'Vazirmatn', 'Sahel', 'B Roya', sans-serif` | `34–38 px` | `26–28 pt` | `700`, `line-height: 1.35` |
| **Body Bullets (Core)** | `'Vazirmatn', 'Sahel', 'B Roya', sans-serif` | `34–38 px` | `26–28 pt` | `500`, `line-height: 1.65` |
| **Table Cells & Backup Body** | `'Vazirmatn', 'Sahel', 'B Roya', sans-serif` | `27–30 px` | `20–22 pt` | `500`, `line-height: 1.5` |
| **KPI Big Figure** | `'Inter', 'Calibri', 'Arial', sans-serif` | `52–68 px` | `39–51 pt` | `700`, `font-variant-numeric: tabular-nums` |
| **Latin / Units / Formulas** | `'Inter', 'Calibri', 'Arial', sans-serif` | Inherits (`>= 27 px`) | `>= 20 pt` | `direction: ltr; unicode-bidi: isolate;` |
| **IDs / Specs / Code** | `'JetBrains Mono', 'Fira Code', monospace` | `27–30 px` | `20–22 pt` | `500`, `direction: ltr; unicode-bidi: isolate;` |
| **Footer `[Source: ...]`** | `'Inter', 'Vazirmatn', sans-serif` | `15 px` | `11 pt` | `400`, `#7A8A94`, `direction: ltr` |

### Strict BiDi & Number Formatting Rules
1. Wrap **every** English acronym (`SAVD`, `FFT`, `TAM`, `COGS`, `RFB`, `M16×1.5`), unit (`mm`, `kg`, `Hz`, `cSt`, `MT`, `um/N`), date (`1405/09/12` or `2026-12-03`), and decimal/range (`924.84`, `130-210`, `0.75`) in `<span dir="ltr" class="ltr-num">...</span>`.
2. **Zero `U+066B` / `U+066C` characters:** Always use ASCII `.` for decimals and `,` for thousands inside `.ltr-num` spans (`4,210.99 MT`, never `۴٫۲۱۰٬۹۹`).
3. Use Persian characters for prose and Jalali dates where styled in prose (`۱۴۰۵/۰۹/۱۲`), keeping numeric metrics uniform across charts and tables.

---

## 4. Stage Geometry, Safe Margins & Minimal Corner Chrome

Inspired by `srs_presentation`'s full-bleed 16:9 stage (`100vw × 56.25vw`, `max-width: 177.78vh`), adapted for crisp white-background HTML layout:

- **Logical Coordinate Space:** `1920px × 1080px` (fixed internal layout scaled uniformly via JS `transform: scale(min(vw/1920, vh/1080))` so coordinates **never wrap unpredictably** across laptops, projectors, or 4K TVs).
- **Safe Margins:**
  - `padding-inline: 96px` (`5%` left & right)
  - `padding-top: 72px` (`6.7%`)
  - `padding-bottom: 92px` (`8.5%`, leaving clear breathing room above the subtle bottom chrome)
- **Bottom Chrome (Subtle, Non-Intrusive, Zero Borders):**
  - **Bottom-Left (`.deck-logos`):** `ut_logo.png` + `mirasa-logo.svg` (`height: 36px`, `opacity: 0.55`). Automatically hidden on `Slide 01 (Cover)` and `Slide 12 (Thank You)` via `data-hide-chrome="true"` (since Cover already showcases full-size branding).
  - **Bottom-Center (`.deck-source`):** Single-line `[Source: ...]` attribution (`15px`, `#7A8A94`, `dir="ltr"`), dynamically populated from `section[data-source]`.
  - **Bottom-Right (`.deck-status`):** Minimalist `Presenter Role · Slide Input / Total` indicator (`#speaker-badge` + clickable `<input id="slide-num-input">` + `/ 12`), matching `srs_presentation`'s direct slide-jump UX.
- **Hidden Presenter HUD (`H` key) & Backup Drawer (`B` key):**
  - `H` opens a sleek floating top-corner dark translucent card (`rgba(32, 43, 50, 0.94)`) visible only during rehearsal/operator control: displays **Current Slide**, **Speaker Name**, **Global Elapsed (`00:00 / 18:00`)**, **Slot Countdown (`03:00` -> Amber at `0:30` -> Red at `0:00`)**, and the **Detailed Spoken Notes** for the active slide.
  - `B` toggles a compact slide-picker overlay to jump directly to any Core (`01–12`) or Backup (`B1–B8`) slide during jury Q&A without flipping linearly.

---

## 5. Layout Archetypes (General Template Catalog)

All 20 slides compose cleanly from **7 reusable CSS layout archetypes** implemented in `template/css/theme.css`:

| Archetype Class | Visual Geometry (`1920×1080`) | Used On Slides | Key Design Rule |
| :--- | :--- | :--- | :--- |
| `.layout-cover` | Top corner dual logos (`mirasa-logo.svg` left, `ut_logo.png` right), centered hero title + hairline accent rule, clean 2-column 6-member grid | `01`, *(T1)* | Zero bottom chrome (`data-hide-chrome="true"`); generous whitespace around hero title |
| `.layout-agenda` | Centered or asymmetrical numbered 6-row horizontal track (`01`..`06`) with right-aligned topic and left-aligned owner/role tag | `02` | Each item reveals sequentially or in 3 pairs; zero card borders, only `1px` hairline separators |
| `.layout-split` | Asymmetric 2-column grid (`42%` RTL bullets / `54%` Visual Anchor, `4%` gap) | `03`, `04`, `06`, `08`, `09`, `B1`, `B2`, `B3`, `B6`, `B8`, *(T2)* | Charts/CAD images sit directly on `#FFFFFF` (no heavy box borders); max 6 bullets |
| `.layout-triad` | 3 equal vertical columns (`1fr 1fr 1fr`, `28px` gap) with `3px` top accent rule + 3 concise horizontal footer bullets below | `05`, *(T3)* | Subtle `#F7F9FA` card surface with zero drop shadow; clear role differentiation |
| `.layout-matrix` | Full-width **Booktabs** table (top `2px #202B32`, header `1.5px`, row `1px #DDE4E8`, bottom `2px`; **zero vertical lines**) | `07`, `11`, *(T4)* | `font-size >= 27px` in every cell; `Mirasa` column tinted `#F2F7FB` with bold `#005A9C` header |
| `.layout-timeline` | Horizontal 4-phase milestone track (`flex` nodes connected by hairline axis + diamond `Go/No-Go` gate markers) above concise 6-bullet summary | `10`, *(T5)* | Distinct gate badges (`Gate 1: M3`, `Gate 2: M7`) in `#005A9C` / `#D55E00` |
| `.layout-closing` | Serene centered typographic lockup + minimal email/lab lines + small subtle brand mark | `12`, *(T6)* | `data-hide-chrome="true"`; no decorative clutter |

---

## 6. Per-Slide Design Blueprint (`Slides 01–12` + `B1–B8`)

| Slide | Owner | Archetype | Visual Anchor / Asset Path | `.step` Reveals | Specific Visual Guardrails |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **`01`** | CEO | `.layout-cover` | `Shared Assets/mirasa-logo.svg` + `ut_logo.png` | `0` (instant) | Keep title >= `60px`; 6 lines max; `data-hide-chrome="true"` |
| **`02`** | CEO | `.layout-agenda` | Minimal numbered index + owner pills | `3` (pairs) | Highlight active presenter badge color subtly; max 6 words/row |
| **`03`** | CPO | `.layout-split` | Clean inline SVG cantilever chatter schematic (`L/D = 8`) | `3` | Animate/reveal `Pain` -> `Why Competitors Fail` -> `TRL 2–3 Honest State` |
| **`04`** | CTO | `.layout-split` | Step 1: `Phase 2/CAD/SAVD_Longitudinal_Section.jpg`<br>Step 2–3: `Phase 2/Pitch_Deck_Prep/charts/chart_frf_2curve.png` | `3` | Swap cutaway cleanly to `FRF` chart on Step 2 so only **1 visual** shows at a time |
| **`05`** | CMO | `.layout-triad` | 3-Column `User / Buyer / Decision-Maker` + 3 bottom lines | `2` | Columns in Step 1 (`User`, `Buyer`, `Decision-Maker`); entry wedge & barrier in Step 2 |
| **`06`** | CMO | `.layout-split` | `Phase 2/Pitch_Deck_Prep/charts/chart_market_tam_sam_som.png` | `2` | Highlight `0/50` interview honesty line in muted amber `#D55E00` |
| **`07`** | CBDO | `.layout-matrix` | 5-row × 5-col Booktabs Competitor Table | `2` | Row-by-row or Price/Service emphasis; `>= 27px` cell text; zero vertical gridlines |
| **`08`** | CBDO | `.layout-split` | `Phase 2/Pitch_Deck_Prep/charts/chart_cogs_localization_2bar.png` | `2` | Emphasize `1,380.36 MT` B2B & `-47.5%` COGS drop (`924.84 -> 485.28 MT`) |
| **`09`** | COO | `.layout-split` | Clean SVG/CSS proportional allocation bar (`4,210.99 MT` + `Ph1/Ph2` split) | `2` | Explicitly style `0.00 MT` Row 6 & `FKM` exclusion in crisp neutral/slate tag |
| **`10`** | COO | `.layout-timeline` | 4-phase horizontal gate track (`M1–M3`, `M4–M5`, `M6–M7`, `M8–M9`, `Ph3`) | `3` | Highlight `Gate 1 (909.59 MT)` before tungsten purchase as the hero takeaway |
| **`11`** | CEO | `.layout-matrix` | 6-row Booktabs Team Accountability Table | `1` | Ensure all 6 student IDs (`ltr-num`) and deliverables (`<= 6` words) fit with >= `27px` |
| **`12`** | CEO | `.layout-closing` | Centered `mirasa-logo.svg` watermark + clean text | `0` | Pure calm white space; `data-hide-chrome="true"` |
| **`B1`** | CTO | `.layout-split` | `Phase 2/CAD/SAVD_Transverse_Section_AA.jpg` | `0` | Backup badge `B1 · CTO` top-left; `28px` technical specs |
| **`B2`** | COO | `.layout-split` | `Phase 2/Pitch_Deck_Prep/charts/chart_cogs_localization_2bar.png` | `0` | Show `100%` baseline vs `125%` stress vs `485.28 MT` localized |
| **`B3`** | COO | `.layout-split` | `Phase 2/Pitch_Deck_Prep/charts/chart_y1_cashflow_2curve.png` | `0` | 3-level Break-Even summary + `-1,011.62 MT` Base cash trough |
| **`B4`** | CBDO | `.layout-triad` | 3 clean cards: `US3447402A (Expired)`, `KM4X63 / MAQ (FTO)`, `OFAC 2.00×` | `0` | Crisp legal/customs risk summary |
| **`B5`** | CPO | `.layout-matrix` | Validation Status Table (`Simulation` vs `TEST-001..012` vs `INT-001..050` vs `RFQs`) | `0` | Stark `#D55E00` `0/12` and `0/50` transparency badges |
| **`B6`** | CTO | `.layout-split` | `chart_sld_2curve.png` + `chart_chatter_time_2curve.png` (clean side-by-side or toggle) | `0` | Clean LTR formula block for `H(w)`, `Sims 2007`, `b_lim`, and `RK4` (`-97.7%`) |
| **`B7`** | CEO | `.layout-matrix` | Capital Gate Table (`Ph1 909.59` vs `Ph2 3,301.41` vs `Ph3 11,438.28` + `FKM` note) | `0` | Footnote comparing superseded `5%` (`3,684.83 MT`) vs locked `20%` (`4,210.99 MT`) |
| **`B8`** | CTO | `.layout-split` | `Phase 2/Simulations/path1_fft_reduction.png` + `path3_operator_tuning_curve.png` | `0` | Highlight `-61.2 dB` comb notch & unidirectional tightening (`0.29` / `1.62` turns) |

---

## 7. Print-to-PDF & Pre-Delivery QA Checklist

1. **Browser Rendering:** Serve locally via Python `http.server` (or open `index.html` directly; all assets use relative paths with zero backend required).
2. **PDF Export (`Chrome / Edge` Print -> Save as PDF):**
   - `@media print` automatically forces `size: 1920px 1080px` (or `13.333in 7.5in` landscape), `margin: 0`, forces all `.step` elements to `opacity: 1`, hides `#presenter-hud` and `#backup-drawer`, and inserts exact page breaks between `<section class="slide">`.
   - Enable **"Background graphics"** in browser print settings so subtle `#F2F7FB` table highlights and SVG fills render in PDF.
3. **Final Pre-Defense Verification:**
   - Every core slide `01–12` inspected at 100% fullscreen `16:9` (`F` key) with zero clipped text, zero horizontal scrollbars, zero font sizes below `27px` (except `[Source: ...]`), and zero `U+066B`/`U+066C` characters.
