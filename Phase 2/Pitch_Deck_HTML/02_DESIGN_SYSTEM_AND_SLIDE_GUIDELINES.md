# Mirasa (میراسا) — Minimalist White-Background Design System, Typography, Palette & Dynamic Coding Guidelines

**Design Lineage:** Engineered directly from `D:\Personal Files\Semester 5\Mechanical Vibrations\#Presentations\#Ours` (`AmiraliNotFound/srs_presentation`) minimalist stage architecture (`Zero Website Chrome`, `Spoken Script in HUD Only`, `One Visual Idea Per Screen`, `65-Inch TV / 6-Meter Readability`, `Corner Logo & Minimal Footer Handling`), inverted to **Pure `#FFFFFF` White Mode** per University of Tehran [`Pamphlet.pdf` §14-2](../../00_Guidelines%20&%20References/UT_ENGINEERING_PAMPHLET_GUIDELINES.md).

---

## 1. The 5 Non-Negotiable Visual Invariants

1. **Pure White `#FFFFFF` Canvas & Zero Decorative Clutter:**
   - The browser viewport, `1920×1080` stage, every `<section class="slide">`, and every Canvas/SVG figure background must be strictly **`#FFFFFF`**.
   - **Forbidden:** Dark backgrounds, gradient fills, stock photos behind text, drop-shadow cards, pill-badge clouds, or recurring top header banners/dividers across the full screen.
   - **Whitespace Budget:** Keep **>= 40%** of every 16:9 canvas open white space.
2. **Spoken Script Lives in `slides-config.js` / `data-speaker-notes` ONLY:**
   - Never render explanatory paragraphs or presenter reminders on the visible slide.
   - All spoken scripts, handoff lines, and transparency disclosures live in the slide manifest (`slides-config.js`) and render inside the hidden **Presenter HUD** (toggled with `H`).
3. **Rule of 6 & Instant Scannability (`Pamphlet.pdf` §14-2):**
   - Core slides (`01–12`) carry **<= 6 lines/bullets**, each **<= 6 words** (or compact tabular cells).
   - Bold only decisive metrics (`font-weight: 700`) in high-contrast accent ink.
4. **One Visual Anchor Per Screen (Progressive `.step` Reveals):**
   - Never stack two dense charts or tables on one slide. Reveal bullets, triad cards, or timeline gates progressively with `Space` / `→` (`.step`), and use `.visual-swap` when transitioning between CAD cutaway and dynamic simulation plots.
5. **65-Inch TV / 6-Meter Readability (`>= 20 pt` Floor):**
   - On the canonical `1920×1080` logical stage (`13.333 × 7.500 in` at `144 px/in`), **`20 pt` = `26.7 px` -> strict floor `27 px` (`--fs-min: 27px`)** for all body text, bullets, labels, and table cells.
   - Only the subtle bottom-center `[Source: ...]` micro-caption (`15 px` / `~11 pt`) may sit below `27 px`.

---

## 2. Complete Typography System (Persian + Latin + Math + Code)

### 2.1 Font Stacks & Hard Rules

| Role | Primary Webfont | System / Fallback Stack | Stage Size (`1920×1080`) | Print `pt` | Hard Typographic Rules |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Cover Hero** | `Vazirmatn` (`800`) | `'Sahel', 'IRANSans', 'B Roya', Tahoma, sans-serif` | `64 px` | `48.0 pt` | **`letter-spacing: 0` strictly** on all Persian text so cursive joins never break |
| **Slide Title** | `Vazirmatn` (`800`) | `'Sahel', 'IRANSans', 'B Roya', sans-serif` | `50 px` | `37.5 pt` | `line-height: 1.25`; single line preferred |
| **Card / Section Head** | `Vazirmatn` (`700`) | `'Sahel', 'B Roya', sans-serif` | `34–38 px` | `25.5–28.5 pt` | `line-height: 1.35` |
| **Core Body & Bullets** | `Vazirmatn` (`500`) | `'Sahel', 'B Roya', sans-serif` | `34–36 px` | `25.5–27.0 pt` | `line-height: 1.60` |
| **Table Cells / Backup** | `Vazirmatn` (`500`) | `'Sahel', 'B Roya', sans-serif` | `27–30 px` | `20.25–22.5 pt` | Never drop below `27 px` |
| **KPI Hero Numbers** | `Inter` (`700`) | `'Calibri', 'Arial', sans-serif` | `52–68 px` | `39–51 pt` | `font-variant-numeric: tabular-nums; direction: ltr;` |
| **Latin / Units / Footer** | `Inter` (`400–600`) | `'Calibri', 'Arial', sans-serif` | `>= 27 px` (footer `26 px`) | `>= 20.25 pt` | Always wrap in `.ltr-num` or `.en-term` (`unicode-bidi: isolate`) |
| **Specs / IDs / Code** | `JetBrains Mono` (`500`) | `'Fira Code', Consolas, monospace` | `27–30 px` | `20.25–22.5 pt` | Student IDs (`810603264`), part codes (`MECH-008`), thread specs (`M16x1.5`) |
| **Equations** | `KaTeX` (`Latin Modern`) | `'Latin Modern Math', 'CMU Serif', serif` | `34–44 px` | `25.5–33 pt` | Render inside `dir="ltr"` math containers |
| **Bottom `[Source: ...]`** | `Inter` (`400`) | `'Vazirmatn', sans-serif` | `15 px` | `11.25 pt` | Single line at bottom-center (`#7A8A94`, `dir="ltr"`) |

### 2.2 BiDi & Numeral Integrity
1. Wrap **every** English term, acronym, number, unit, percentage, date (`1405/09/12` or `2026-12-03`), and equation inside `<span dir="ltr" class="ltr-num">...</span>` (or `.mono` for IDs/codes).
2. **Zero `U+066B` / `U+066C` characters:** Always use ASCII `.` for decimals (`4,210.99 MT`) and ASCII `,` for thousands (`10,000 cSt`).
3. **Never apply positive `letter-spacing` to Persian text**—only Latin headings, badges, and footer counters may use subtle tracking.

---

## 3. White-Mode Color Palette & Contrast Matrix

Adapted from [`Shared Assets/mirasa-logo.svg`](../../Shared%20Assets/mirasa-logo.svg) (`#202B32` slate, `#468BB9` wave blue, `#D98A36` tungsten core) and Okabe-Ito colorblind-safe chart standards (`#005A9C` vs `#D55E00`):

### 3.1 Neutral Surfaces & Ink Hierarchy (`75%` of Canvas)

| Token | Value | CSS Variable | Contrast vs `#FFFFFF` | Usage |
| :--- | :--- | :--- | :---: | :--- |
| **Canvas Pure White** | `#FFFFFF` | `--bg-canvas` | `1.0 : 1` | Viewport, stage, all slides, Canvas/SVG backgrounds |
| **Whisper Surface** | `#F8FAFB` | `--bg-subtle` | — | Triad cards, placeholder card tint (`1px` hairline, zero shadow) |
| **Mirasa Highlight Tint** | `#F1F6FA` | `--bg-accent-soft` | — | Active Mirasa column in competitor table, Gate 1 node tint |
| **Primary Ink** | `#202B32` | `--ink-primary` | **`14.9 : 1` (AAA)** | Slide titles, body text, table headers, wordmark |
| **Secondary Ink** | `#475863` | `--ink-secondary` | **`7.2 : 1` (AAA)** | Subtitles, card body, competitor table cells |
| **Muted Ink** | `#7A8A94` | `--ink-muted` | `3.5 : 1` | Subtle `[Source: ...]` micro-caption, secondary metadata |
| **Footer Subtle Ink** | `rgba(32, 43, 50, 0.42)` | `--ink-footer` | Subtle chrome | Bottom-right `Presenter • 01 / 20` indicator (matches `#Ours` `0.45` subtlety) |
| **Hairline Border** | `#E2E8ED` | `--border-hairline` | — | Booktabs rules, timeline connectors, subtle card dividers |

### 3.2 Semantic Brand & Okabe-Ito Accents (`15%` Visuals + `10%` Emphasis)

| Token | Value | CSS Variable | Contrast vs `#FFFFFF` | Usage & Colorblind Pairing |
| :--- | :--- | :--- | :---: | :--- |
| **Mirasa Engineering Blue** | `#005A9C` | `--accent-blue` | **`7.1 : 1` (AAA)** | **Solid curves**, Mirasa KPIs, primary engineering targets (`SAVD Set B`) |
| **Mirasa Wave Blue** | `#468BB9` | `--brand-blue` | `3.7 : 1` (large/UI) | Bullet dots, cover accent bar, structural underlines (never tiny body text) |
| **Chatter / Alert Vermilion** | `#D55E00` | `--accent-amber` | **`4.6 : 1` (AA)** | **Dashed curves**, uncontrolled chatter, `0/12` / `0/50` gap flags, sanctions stress |
| **Tungsten Core Gold (Graphic)** | `#D98A36` | `--brand-gold` | Graphical fill | Tungsten `W-Ni-Fe` core circle & physical cutaway accents (per `mirasa-logo.svg`) |
| **Tungsten Amber (Text-Safe)** | `#9A5B13` | `--ink-gold` | **`5.1 : 1` (AA)** | Any text-level gold/amber emphasis on `#FFFFFF` |
| **Verified / Safe Green** | `#1B7A4A` | `--accent-green` | **`5.3 : 1` (AA)** | `SF >= 1.5`, `-78.2%` FRF reduction, `-47.5%` COGS drop, Gate Pass |

### 3.3 Color Area Rule (`75 / 15 / 10`) & Forbidden Colors
- **`75%`** Pure white `#FFFFFF` open space and neutral `#202B32` / `#475863` typography.
- **`15%`** Technical diagram/chart strokes (`#005A9C` solid vs `#D55E00` dashed) and `#F8FAFB`/`#F1F6FA` whisper tints.
- **`10%`** High-emphasis KPI figures and active gate highlights.
- **Strictly Forbidden on `#FFFFFF`:** Pale yellow (`#FFB703`), bright cyan (`#58C4DD`), or light coral (`#FF644E`) as text or thin strokes—those belong exclusively to `#000000` dark mode (`srs_presentation`).

---

## 4. Exact `#Ours`-Derived Logo Handling & Minimal Footer Rules (White-Mode)

Directly translated from `D:\Personal Files\Semester 5\Mechanical Vibrations\#Presentations\#Ours\presentation\{index.html, css/style.css, js/main.js}` into pure `#FFFFFF` stage coordinates:

### 4.1 Corner Chrome Placement (Anchored Inside `#stage` `1920×1080`)
Anchoring `.deck-logos-minimal`, `.deck-source`, and `.deck-status-minimal` inside the scaled `1920×1080` `#stage` guarantees identical proportions on laptops, 1080p projectors, and 65-inch 4K TVs:

1. **Bottom-Left Institutional & Brand Logos (`.deck-logos-minimal` at `bottom: 28px; left: 42px;`):**
   - Renders `logo_eng_blue.png` (UT Faculty of Engineering), `logo_ut_blue.png` (University of Tehran), and `mirasa-logo.svg` (`height: 34px`, `gap: 14px`).
   - **Monochrome Subtle Styling on Slides `02–11` & `B1–B8`:** Styled cleanly with `filter: grayscale(100%) brightness(0.32); opacity: 0.42;` — matching `#Ours`'s `logo_eng_gray.png` + `logo_ut_gray.png` (`opacity: 0.45`) with **zero background pills or borders**.
   - **Hidden on Slide `01` (Cover):** `.deck-logos-minimal.is-hidden` (`opacity: 0`) because Slide `01` already displays full-color institutional and brand logos in the cover header (`#Ours` rule: `this.currentSlideIndex === 0` hides bottom-left logos).
   - **Faded on Slide `12` (Closing):** Smoothly fades out (`opacity: 0`, `transition: opacity 0.65s ease`) via `.footer-faded` when `data-hide-footer="true"` is active.

2. **Bottom-Right Presenter & Clickable Page Counter (`.deck-status-minimal` at `bottom: 28px; right: 42px;`):**
   - Strictly isolated `direction: ltr; unicode-bidi: isolate;` so Persian RTL page direction **never** reverses the counter!
   - Format: **`<span id="speaker-badge">S. Sharifi</span> • <input id="slide-num-input" value="01"> / <span id="slide-total">20</span>`** (plus an unobtrusive `· B1` pill when viewing a backup slide, or `· Draft` if viewing a placeholder).
   - **Typography:** `font-family: var(--font-en); font-size: 26px; font-weight: 500; color: rgba(32, 43, 50, 0.42);`.
   - **Direct Page Jump UX (Exact `#Ours` Behavior):**
     - Clicking `#slide-num-input` calls `e.stopPropagation()` and selects the 2-digit number.
     - Typing `1`–`20` or `B1`–`B8` and pressing `Enter` jumps immediately to that slide, blurs the input, and returns focus to `#stage` (`{ preventScroll: true }`) so `Space` immediately advances!
     - Pressing `Escape` or blurring restores the active slide number cleanly without advancing.
   - **Hidden on Closing:** Fades out smoothly (`.footer-faded`) on Slide `12` (`data-hide-footer="true"`), while remaining visible on Slide `01` (`01 / 20`).

3. **Bottom-Center Source Line (`.deck-source` at `bottom: 30px; left: 50%; transform: translateX(-50%);`):**
   - Displays `[Source: ...]` (`15 px`, `#7A8A94`, `dir="ltr"`) automatically populated from each slide's manifest `source` field, hidden on Cover and Closing.

4. **No Redundant Top Presenter Tags:**
   - Matching `#Ours`, presenter names are NOT duplicated in top slide banners—the minimal bottom-right footer (`S. Sharifi • 01 / 20`) owns speaker attribution cleanly, leaving slide headers ultra-minimal (`max 2–6 words`).

---

## 5. Dynamic Coding & 20-Slide Placeholder Architecture

### 5.1 Single-Manifest Registry (`presentation/js/slides-config.js`)
- `window.MIRASA_SLIDES` defines all **`20` slides (`SLIDE-01`..`SLIDE-12` + `B1`..`B8`)** in exact sequence with: `id`, `num`, `isBackup`, `titleFa`, `subtitleEn`, `speaker`, `speakerShort`, `role`, `timeBudget`, `window`, `status` (`"built"` | `"placeholder"`), `archetype`, `asset`, `hideLogos`, `hideFooter`, `source`, `plannedBullets`, and `notes`.
- **Automatic Placeholder Generation:** On startup, `deck.js` inspects the DOM for `<section class="slide" data-slide-id="...">`.
  - Hand-crafted slides (`SLIDE-01`, `SLIDE-02`, `SLIDE-04`, `SLIDE-12`) mount directly with full rich visuals and dynamic canvases.
  - Any slide not yet custom-built (`SLIDE-03`, `05–11`, `B1–B8`) is **automatically synthesized in-place** as a calm architectural `.layout-placeholder` `<section>` showing:
    1. Minimal status tag (`PLACEHOLDER · PENDING DESIGN`) + owner & time window (`01:30–04:30 · 180 s`).
    2. Planned slide title (`Rule of 6` headline).
    3. Target layout archetype + SSOT visual asset path (`Phase 2/CAD/...`, `charts/...`).
    4. Exact planned bullet points from `01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md` so the team can **rehearse the full 18-minute flow immediately** even while individual slides are built iteratively.

### 5.2 Dynamic Canvas / Interactive Physics Coding (`presentation/js/visuals.js`)
1. **Hi-DPI Scaling:** Every `<canvas>` scales its backing store by `window.devicePixelRatio` (`>= 2×` on Retina/4K) while drawing in logical CSS pixels on a `#FFFFFF` background.
2. **Zero Idle CPU:** `MirasaVisuals` attaches `requestAnimationFrame` loops **only** to the currently active slide and cancels them immediately upon `goToSlide(...)`.
3. **Pointer Safety:** Interactive controls (`.sim-controls`, sliders, preset buttons) call `e.stopPropagation()` so adjusting physics parameters never triggers slide advancement.
4. **Live Physics Fidelity (`Slide 04`):** The interactive FRF plotter evaluates the exact nondimensional 2-DOF `SAVD` receptance (`m1 = 4.85 kg`, `f1 = 140.0 Hz`, `zeta1 = 0.022`, `m_d = 2.986 kg`, `phi_d = 0.72` -> `mu = 0.319`, `zeta_d = 0.23`) across `80–240 Hz` as the presenter sweeps `M16×1.5` screw turns (`0.00–4.00 turns`, `130–210 Hz`), hitting the exact `-78.2%` peak reduction (`6.06 -> 1.32 um/N`) at `Sims 2007` optimum (`133.8 Hz`, `0.29 turns`).
5. **Print Snapshot Compatibility (`@media print`):** Static `<svg>` diagrams and Canvas plots render cleanly when exporting to 16:9 landscape PDF (`13.333in × 7.5in`), with all `.step` elements revealed and HUD/drawer hidden.

---

## 6. Per-Slide Design Blueprint (`20 Slides Total`)

| Slide | Owner | Archetype | Dynamic / Visual Anchor | `.step`s | Status |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **`01`** | `S. Sharifi` | `.layout-cover` + **Live Canvas** | Live 60fps `Mirasa` Damping Wave Canvas + `logo_ut_blue` / `logo_eng_blue` / `mirasa-logo.svg` | `0` | `[x]` Built |
| **`02`** | `S. Sharifi` | `.layout-agenda` (**Manifest-Driven**) | Auto-populated 6-member timeline grid from `MIRASA_SLIDES` | `3` | `[x]` Built |
| **`03`** | `S. Asadi` | `.layout-split` + Inline SVG | Cantilever `L/D=8` chatter vs stable cut SVG schematic | `3` | `[ ]` Placeholder |
| **`04`** | `A. Navidi` | `.layout-split` + **Live 2-DOF Physics** | `SAVD_Longitudinal_Section.jpg` <-> **Interactive `M16×1.5` FRF Tuner Canvas (`80–240 Hz`)** | `3` | `[x]` Built |
| **`05`** | `T. Abouei` | `.layout-triad` | 3-Column `User / Buyer / Decision-Maker` + entry wedge | `2` | `[ ]` Placeholder |
| **`06`** | `T. Abouei` | `.layout-split` | `chart_market_tam_sam_som.png` + `0/50` transparency | `2` | `[ ]` Placeholder |
| **`07`** | `A. Kakavand` | `.layout-matrix` | 5-row Booktabs Competitor Table (`>= 27px`) | `2` | `[ ]` Placeholder |
| **`08`** | `A. Kakavand` | `.layout-split` | `chart_cogs_localization_2bar.png` (`-47.5%` COGS) | `2` | `[ ]` Placeholder |
| **`09`** | `M. Besharat` | `.layout-split` | Live SVG stacked allocation bar (`4,210.99 MT`) | `2` | `[ ]` Placeholder |
| **`10`** | `M. Besharat` | `.layout-timeline` | 4-phase horizontal gate track (`Gate 1 M3` -> `Ph3`) | `3` | `[ ]` Placeholder |
| **`11`** | `S. Sharifi` | `.layout-matrix` | 6-row Booktabs Team Accountability Table | `1` | `[ ]` Placeholder |
| **`12`** | `S. Sharifi` | `.layout-closing` | Serene centered `mirasa-logo.svg` + `data-hide-footer="true"` fadeout | `0` | `[x]` Built |
| **`B1–B8`** | Per Owner | Backup Matrix / Split | CAD cross-section, `COGS`, `Y1` Cash Flow, `FTO`, `0/12` & `0/50` status, `SLD`/`RK4`, Gates, `FFT` comb | `0` | `[ ]` Placeholders |
