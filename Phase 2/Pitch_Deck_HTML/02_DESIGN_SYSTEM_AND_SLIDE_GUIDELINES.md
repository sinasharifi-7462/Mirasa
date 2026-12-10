# Mirasa (میراسا) — Minimalist White-Background Design System, Typography, Palette & Dynamic Coding Guidelines

**Design Lineage:** Engineered directly from `D:\Personal Files\Semester 5\Mechanical Vibrations\#Presentations\#Ours` (`AmiraliNotFound/srs_presentation`) minimalist stage architecture (`Zero Website Chrome`, `Spoken Script in HUD Only`, `One Visual Idea Per Screen`, `65-Inch TV Readability`, `Corner Logo & Minimal Footer Handling`), inverted to **Pure `#FFFFFF` White Mode** per University of Tehran [`Pamphlet.pdf` §14-2](../../00_Guidelines%20&%20References/UT_ENGINEERING_PAMPHLET_GUIDELINES.md).

---

## 1. The 9 Non-Negotiable Visual & Editorial Invariants

1. **Pure White `#FFFFFF` Canvas & Zero Decorative Clutter:**
   - The browser viewport, `1920×1080` stage, every `<section class="slide">`, and every Canvas/SVG figure background must be strictly **`#FFFFFF`**.
   - **Forbidden:** Dark backgrounds, gradient fills, stock photos behind text, drop-shadow cards, top-left section kickers, bottom `[Source: ...]` strips, or recurring divider banners.
   - **Whitespace Budget:** Keep **>= 40%** of every 16:9 canvas open white space.
2. **12 Core Slides Only (`01 / 12` .. `12 / 12`):**
   - Zero backup slides inside the presentation deck. Probable jury defense numbers and equations live in [`JURY_QA_CHEATSHEET.md`](./JURY_QA_CHEATSHEET.md) for fast skimming.
3. **Spoken Script Lives in `slides-config.js` ONLY:**
   - Never render explanatory paragraphs or presenter reminders on the visible slide. All spoken scripts and handoffs live in `window.MIRASA_SLIDES[].notes` and display exclusively in the hidden **Presenter HUD** (`H`).
4. **Rule of 6 & Progressive `.step` Reveals:**
   - Core slides carry **<= 6 lines/bullets**, each **<= 6 words** (or compact tabular cells), revealed progressively with `←` (`ArrowLeft`) or `Space`.
5. **65-Inch TV @ 7-Meter Distance Optical Floor (`>= 32 px`):**
   - On a `65"` 16:9 display (`1439 mm` wide) viewed from **`7 m`**, `1 px` at `1920×1080` equals `0.75 mm`. Achieving effortless `24 mm+` physical cap height requires a **strict `>= 32 px` (`--fs-min: 32px`) floor across ALL visible characters** (bullets, cards, cover metadata, tables, placeholder details, footer, and interactive controls; Canvas plot ticks/legends `>= 28–30 px`).
6. **Startup Naming Rule (No `SAVD` in Name):**
   - Never include `SAVD` in the startup or product name on slides. Use only **«میراسا»** on Persian slides (or `Mirasa` only in English/code contexts).
7. **Minimal English Usage on Slides:**
   - Keep slides in natural, clean Persian. Avoid unnecessary English words, duplicate English brand translations (such as `(Mirasa)` next to `میراسا`), English UI labels (`Slides`, `CEO/CTO`), or internal engineering codes (`Set B`) on jury-facing slides. Limit English strictly to unavoidable technical symbols and units (`FFT`, `Hz`, `mm`, `kg`, `M16×1.5`, `FKM`, `PTFE`, `L/D`).
8. **True Progressive Entry (`Step 0` = Title Only, One-by-One Reveal):**
   - Every content slide must enter cleanly with **only the title visible** (zero pre-dumped bullets, rows, or full visuals). Text bullets, table rows, and visual sub-stages appear smoothly one-by-one on `←` via `data-step` grouping and `VisualEngine.onStep()`.
9. **Zero Cross-Panel Redundancy:**
   - Never duplicate the same bullets, facts, or captions across both the text side and the visual/table panel. Each visual element must carry distinct information, and self-labeled schematics must not carry redundant text captions underneath.

---

## 2. Complete Typography System (`Anjoman` + `Inter` + `JetBrains Mono`)

### 2.1 Font Stacks & Local OpenType Mapping

Because Fontiran `Anjoman` TTFs on Windows declare distinct OpenType subfamily names (`Anjoman Regular`, `Anjoman Medium`, `Anjoman SemiBold`, `Anjoman Bold`, `Anjoman ExtraBold`, `Anjoman Black`), [`presentation/css/style.css`](./presentation/css/style.css) registers explicit `@font-face` rules for weights `400`–`900` so every weight renders crisply without synthetic bolding.

| Role | Font Family | Stage Size (`1920×1080`) | Physical Height on 65" TV | Hard Typographic Rules |
| :--- | :--- | :---: | :---: | :--- |
| **Cover Hero** | `"Anjoman"` (`900` Black) | `72–76 px` | `54–57 mm` | **`letter-spacing: 0` strictly** on all Persian text |
| **Slide Title** | `"Anjoman"` (`900` Black) | `56 px` | `42 mm` | Clean Persian `<h2>` only; no top-left English kicker |
| **Core Bullets** | `"Anjoman"` (`500`) | `40 px` | `30 mm` | `line-height: 1.50`; Rule of 6 |
| **Card / Agenda Heads** | `"Anjoman"` (`700`) | `36–38 px` | `27–28.5 mm` | Crisp weight separation vs body |
| **Minimum Floor (All Text)** | `"Anjoman"` / `"Inter"` | **`32 px`** | **`24 mm`** | **Zero visible text `< 32 px`** anywhere on stage |
| **Persian Numerals / Dates** | `"Anjoman"` (`600–700`) | `>= 32 px` | `>= 24 mm` | All visible numbers & footer (`۰۱ / ۱۲`) in Persian digits (`tabular-nums`), wrapped in `.ltr-num` where multi-segment |
| **English Acronyms / Specs** | `"Inter"` / `"JetBrains Mono"` | `>= 32 px` | `>= 24 mm` | Wrap unavoidable technical terms (`FFT`, `M16x1.5`) in `.en-term` / `.mono` (`unicode-bidi: isolate`) |
| **Canvas Ticks & Legends** | `"Inter"` (`600–700`) | `28–30 px` | `21–22.5 mm` | High-contrast `#1C262D` / `#43545F` on `#FFFFFF` |

### 2.2 BiDi & Numeral Integrity
1. **Persian Numerals Everywhere (`۰–۹`):** Render all visible numbers on slides, charts, and the footer page counter (`۰۱ / ۱۲`) in Persian digits using `Anjoman` (`tabular-nums`). Wrap multi-segment LTR expressions (dates `۱۴۰۵/۰۹/۱۲`, decimals `۴,۲۱۰.۹۹`, time ranges `۰۱:۳۰–۰۴:۳۰`) inside `<span dir="ltr" class="ltr-num">` and unavoidable technical English terms (`FFT`) in `.en-term`. Do not add English labels or duplicate brand translations where Persian reads naturally.
2. **Zero `U+066B` / `U+066C` characters:** Always use ASCII `.` for decimals (`۴,۲۱۰.۹۹`) and ASCII `,` for thousands (`۱۰,۰۰۰`).

---

## 3. White-Mode Color Palette & Contrast Matrix

Derived from [`Shared Assets/mirasa-logo.svg`](../../Shared%20Assets/mirasa-logo.svg) (`#202B32` slate, `#468BB9` wave blue, `#D98A36` tungsten core) and Okabe-Ito colorblind-safe chart standards (`#005A9C` vs `#D55E00`):

### 3.1 Neutral Surfaces & Ink (`75%` of Canvas)

| Token | Value | CSS Variable | Contrast vs `#FFFFFF` | Usage |
| :--- | :--- | :--- | :---: | :--- |
| **Canvas Pure White** | `#FFFFFF` | `--bg-canvas` | `1.0 : 1` | Viewport, stage, slides, Canvas/SVG backgrounds |
| **Whisper Surface** | `#F8FAFB` | `--bg-subtle` | — | Agenda/Triad/Placeholder cards (`1px` hairline, zero shadow) |
| **Mirasa Highlight Tint** | `#F1F6FA` | `--bg-accent-soft` | — | Built agenda cards, Mirasa table column, Gate 1 highlight |
| **Primary Ink** | `#1C262D` | `--ink-primary` | **`15.4 : 1` (AAA)** | Titles, body text, table headers, canvas axes |
| **Secondary Ink** | `#43545F` | `--ink-secondary` | **`7.6 : 1` (AAA)** | Subtitles, card copy, axis ticks |
| **Muted Ink** | `#6C7D88` | `--ink-muted` | **`4.2 : 1`** | Secondary slide metadata |
| **Footer Ink** | `rgba(28, 38, 45, 0.58)` | `--ink-footer` | `> 4.5 : 1` | Bottom-right `س. شریفی • 01 / 12` indicator |
| **Hairline Border** | `#DDE5EA` | `--border-hairline` | — | Booktabs horizontal rules, timeline axis, card borders |

### 3.2 Semantic Brand & Okabe-Ito Accents (`15%` Visuals + `10%` Emphasis)

| Token | Value | CSS Variable | Contrast vs `#FFFFFF` | Usage & Colorblind Pairing |
| :--- | :--- | :--- | :---: | :--- |
| **Mirasa Engineering Blue** | `#005A9C` | `--accent-blue` | **`7.1 : 1` (AAA)** | **Solid curves**, Mirasa KPIs, primary engineering targets |
| **Mirasa Wave Blue** | `#468BB9` | `--brand-blue` | `3.7 : 1` (large/UI) | Bullet markers, cover rule, agenda border accent |
| **Chatter / Alert Vermilion** | `#D55E00` | `--accent-amber` | **`4.6 : 1` (AA)** | **Dashed curves**, uncontrolled chatter, `0/12` & `0/50` flags |
| **Tungsten Core Gold (Graphic)** | `#D98A36` | `--brand-gold` | Graphical fill | Tungsten core circle & badge accent |
| **Tungsten Amber (Text-Safe)** | `#9A5B13` | `--ink-gold` | **`5.1 : 1` (AA)** | Any text-level gold emphasis on `#FFFFFF` |
| **Verified / Safe Green** | `#1B7A4A` | `--accent-green` | **`5.3 : 1` (AA)** | `SF >= 1.5`, `-78.2%` FRF drop, `-47.5%` COGS drop, Gate Pass |

> **Forbidden on `#FFFFFF`:** Pale yellow (`#FFB703`), light cyan (`#58C4DD`), or light coral (`#FF644E`) as text or thin lines.

---

## 4. Logo Handling, Persian Footer & Swapped RTL Controls

1. **Mark-Only Mirasa Badge (`mirasa-mark.svg`):**
   - Tightly cropped badge (`viewBox="188 88 224 224"`) without the `MIRASA` text underneath, keeping Cover, Footer, and Closing crisp and uncluttered.
2. **Sharp Bottom-Left Logos (`.deck-logos-minimal` at `bottom: 24px; left: 44px;`):**
   - Displays [`logo_eng_blue.png`](./presentation/assets/images/logo_eng_blue.png), [`logo_ut_blue.png`](./presentation/assets/images/logo_ut_blue.png), and [`mirasa-mark.svg`](./presentation/assets/images/mirasa-mark.svg) at `height: 40px`, `opacity: 0.86`, `filter: contrast(1.06)` in **natural sharp brand colors** (no darkening/grayscale muddying!).
   - Hidden on `SLIDE-01` (Cover header already displays full-size logos) and smoothly faded on `SLIDE-12` (`hideFooter: true`).
3. **Persian Minimal Footer (`.deck-status-minimal` at `bottom: 24px; right: 44px;`, `32 px`):**
   - Renders exact Persian member short names: **`س. شریفی`**, **`س. اسدی`**, **`ا. نویدی`**, **`ت. ابویی`**, **`آ. کاکاوند`**, **`م. بشارت`** + `•` + Persian-digit counter `۰۱ / ۱۲` (`#slide-num-input` clickable jump accepting Persian or English digits).
   - **Zero `[Source: ...]` strip** at bottom-center.
4. **Swapped Persian RTL Navigation (`deck.js`):**
   - **`←` (`ArrowLeft`) / `Space` / `PageDown` / Click:** Next step / next slide (matches RTL reading flow).
   - **`→` (`ArrowRight`) / `PageUp` / `Backspace`:** Previous step / previous slide.

---

## 5. Dynamic Coding & Placeholder Standards

- **Manifest (`js/slides-config.js`):** Defines all 12 core slides (`01–12`, `1,080 s` = `18:00`). Any slide with `status: 'placeholder'` is auto-rendered by `deck.js` as a clean `.layout-placeholder` section (`>= 32px` text, zero top-left English kicker) so the full 18-minute rehearsal works immediately.
- **Hi-DPI Canvas (`js/visuals.js`):** Scales backing store by `devicePixelRatio` (`<= 2.5`), clears with `#FFFFFF`, pauses `requestAnimationFrame` loops when inactive, stops pointer propagation inside `.sim-controls`, and uses `>= 28–30 px` ticks/legends + `>= 4.5 px` strokes for 7-meter clarity.
- **Print-to-PDF (`@media print`):** Exports `13.333in × 7.5in` landscape pages with all `.step` elements revealed and HUD/controls hidden.
