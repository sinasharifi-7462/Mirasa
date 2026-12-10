# Mirasa Pitch Deck — Master Cross-Chat Build Checklist (`SLIDE_BUILD_CHECKLIST.md`)

> **Purpose:** Self-contained handoff checklist & specification for building and finalizing every slide of Mirasa's 12-slide pure-white HTML pitch deck across chat sessions. Paste the **Resume Prompt** below into any new chat and pick the next `[ ]` slide.

---

## 1. Non-Negotiable Global Invariants (Every Slide Must Pass)

1. **12 Core Slides Only (`01 / 12` .. `12 / 12`):** Zero backup slides inside the HTML deck. Probable jury defense data lives in [`JURY_QA_CHEATSHEET.md`](./JURY_QA_CHEATSHEET.md) for fast skimming.
2. **Pure `#FFFFFF` White Canvas + Zero Chrome Clutter:**
   - **No bottom `[Source: ...]` line** anywhere on the slides.
   - **No top-left English section kicker** in `.slide-head` (Persian title only).
   - **>= 40%** open white space; zero drop shadows or heavy boxes.
3. **Typography (`Anjoman` + 65" TV @ 7-Meter Distance):**
   - Primary Persian font: **`"Anjoman"`** (mapped via local OpenType `@font-face` `400–900` in `presentation/css/style.css`) with **`letter-spacing: 0` strictly** on all Persian prose, and **`Anjoman Black` (`900`)** on all slide titles, cover hero, and closing title.
   - **Persian Numerals Everywhere (`۰–۹`):** All visible numbers on slides and the footer counter (`۰۱ / ۱۲`) use Persian numerals rendered in `Anjoman` (`tabular-nums`), keeping ASCII `.` for decimals and ASCII `,` for thousands.
   - Isolated LTR numbers/units/dates: `<span dir="ltr" class="ltr-num">` (`Anjoman`) and English acronyms in `.en-term` / `.mono` (`Inter` / `JetBrains Mono`), zero `U+066B`/`U+066C`.
   - **Strict `>= 32px` Optical Floor (`24 mm` cap height on 65" 16:9 TV at `7 m`):** NO visible character on any slide, chart axis, tick, legend, table cell, or footer may drop below `32px` (Canvas ticks `>= 28–30px` bold).
4. **Logo Handling (`mirasa-mark.svg` — Mark Only, Sharp Brand Colors):**
   - Use [`mirasa-mark.svg`](./presentation/assets/images/mirasa-mark.svg) (badge without `MIRASA` text underneath) on Cover, Footer, and Closing.
   - Bottom-left `.deck-logos-minimal` renders [`logo_eng_blue.png`](./presentation/assets/images/logo_eng_blue.png), [`logo_ut_blue.png`](./presentation/assets/images/logo_ut_blue.png), and `mirasa-mark.svg` (`height: 40px`) in cool slate grey matching the footer text (`#697074` via SVG `#footer-ink-blue` + crisp grayscale contrast on `mirasa-mark.svg`) so inner marks stay sharp and distinguishable without stealing attention from slide content; Cover (`SLIDE-01`) keeps full brand colors in the top bar while bottom-left logos are hidden, and `SLIDE-02`..`SLIDE-12` keep continuous quiet slate bottom chrome.
5. **Persian RTL Footer & Controls:**
   - Bottom-right `.deck-status-minimal` (`32px`) displays exact Persian short names: **`س. شریفی`**, **`س. اسدی`**, **`ا. نویدی`**, **`ت. ابویی`**, **`آ. کاکاوند`**, **`م. بشارت`** + `•` + Persian-digit counter `۰۱ / ۱۲` (`#slide-num-input`).
   - **Swapped RTL Keyboard Arrows:** `←` (`ArrowLeft`) / `Space` / `PageDown` = **Next**; `→` (`ArrowRight`) / `PageUp` / `Backspace` = **Previous**.
6. **Spoken Narrative in `slides-config.js` ONLY:** Never put speaker paragraphs on the canvas; use `notes` in `js/slides-config.js` for Presenter HUD (`H`).
7. **Startup Naming Rule (No `SAVD` in Name):** Never include `SAVD` in the startup or product name on slides. Use only **«میراسا»** on Persian slides (or `Mirasa` only in English/code contexts).
8. **Minimal English Usage on Slides:** Write slides in natural, clean Persian. Avoid unnecessary English words, duplicate English brand translations (e.g., `(Mirasa)` next to `میراسا`), English UI labels (`Slides`, `CEO/CTO`), or internal engineering codes (`Set B`) on jury-facing slides. Restrict English strictly to unavoidable technical symbols/units (e.g., `FFT`, `Hz`, `mm`, `kg`, `M16×1.5`, `FKM`, `PTFE`, `L/D`).
9. **True Progressive Entry (`Step 0` = Title Only, One-by-One Choreography):** Every content slide enters cleanly with **only the title visible** (no pre-dumped bullets, cards, or complete visuals on slide arrival). Elements—both text and visual sub-stages—arrive smoothly one-by-one on `←` via `data-step` grouping in `deck.js` and `VisualEngine.onStep()`.
10. **Zero Cross-Panel Redundancy:** Never repeat the same bullet copy, numbers, or captions across both the text column and the visual/table panel. Each panel must carry distinct, complementary information (and omit redundant captions below self-labeled diagrams).
11. **Unambiguous Currency Units (No `م.ت` above 1 Billion Toman):** Never use ambiguous `م.ت` for values ≥ 1 billion Toman — always write explicit **`میلیارد تومان`** (or **`میلیارد`** when context is repeated), and explicit **`میلیون تومان`** for values under 1 billion Toman.

---

## 2. Copy-Paste Resume Prompt for New Chats

```text
We are continuing the Mirasa Phase 2 Pitch Deck in Phase 2/Pitch_Deck_HTML/ on branch feat/pitch-deck-html.
Read these 3 files first:
1. Phase 2/Pitch_Deck_HTML/SLIDE_BUILD_CHECKLIST.md
2. Phase 2/Pitch_Deck_HTML/02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md
3. Phase 2/Pitch_Deck_HTML/01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md

Keep all global invariants strictly intact (12 slides only, Anjoman font w/ Anjoman Black 900 titles, Persian numerals everywhere including ۰۱ / ۱۲ footer, >=32px 65"@7m floor, pure #FFFFFF, no SAVD in startup name — only میراسا, minimal English on slides, Step 0 title-only progressive entry one-by-one, zero cross-panel redundancy, mirasa-mark.svg without text, sharp natural-color footer logos, Persian footer names, swapped Left=Next / Right=Prev RTL controls, zero bottom source / zero top-left kicker).
Let's build and visually verify SLIDE-XX next, update SLIDE_BUILD_CHECKLIST.md and slides-config.js (status: 'built'), and run a 1920x1080 browser screenshot audit.
```

---

## 3. Master Build Status (`12 / 12` Core Slides)

| Slide | Owner (`Footer`) | Budget (`Window`) | Status | Primary Visual / Dynamic Element |
| :---: | :--- | :---: | :---: | :--- |
| **`SLIDE-01`** | `س. شریفی` | `30 s` (`00:00–00:30`) | `[x]` | Option C Centered Cover + UT/ENG + `mirasa-mark.svg` + **Clean Full-Width Horizon Wave** |
| **`SLIDE-02`** | `س. شریفی` | `۶۰ s` (`۰۰:۳۰–۰۱:۳۰`) | `[x]` | **4-Act Pure-Persian Visual Story Arc (`۰۱`–`۰۴`)** |
| **`SLIDE-03`** | `س. اسدی` | `180 s` (`01:30–04:30`) | `[x]` | **Live 60fps Cantilever Chatter Canvas → Hairline Competitor Failure Map** |
| **`SLIDE-04`** | `ا. نویدی` | `180 s` (`04:30–07:30`) | `[x]` | **100% Persian Component Cutaway Canvas → Interactive 2-DOF FRF Tuner** |
| **`SLIDE-05`** | `ت. ابویی` | `90 s` (`07:30–09:00`) | `[x]` | **Option A Box-Free 3-Column Buying Triad + 3-Item Go-to-Market Strip** |
| **`SLIDE-06`** | `ت. ابویی` | `۹۰ s` (`۰۹:۰۰–۱۰:۳۰`) | `[x]` | **Option A 100% Pure-Persian Grouped Bar Canvas (`بازار کل` / `بازار در دسترس` / `سهم سه‌ساله`)** + `۰ از ۵۰` Alert |
| **`SLIDE-07`** | `آ. کاکاوند` | `۹۵ s` (`۱۰:۳۰–۱۲:۰۵`) | `[x]` | **Option A 5×5 Pure-Persian Booktabs Matrix (`>= 32px`)** + `تست کارگاهی نشده` Alert |
| **`SLIDE-08`** | `آ. کاکاوند` | `۸۵ s` (`۱۲:۰۵–۱۳:۳۰`) | `[x]` | **Option A 100% Pure-Persian COGS Canvas (`۹۲۵` → `۴۸۵` م.ت، `-۴۷.۵٪`)** + جهش حاشیه سود (`۳۰٪ ← ۶۱.۸٪`) |
| **`SLIDE-09`** | `م. بشارت` | `۹۵ s` (`۱۳:۳۰–۱۵:۰۵`) | `[x]` | **Option A 100% Pure-Persian Stacked Allocation Bar (`۴.۲۱ میلیارد تومان`)** + فازهای پرداخت + خطوط قرمز بودجه |
| **`SLIDE-10`** | `م. بشارت` | `۸۵ s` (`۱۵:۰۵–۱۶:۳۰`) | `[x]` | **Option A 100% Pure-Persian 4-Stage RTL Gate Timeline** + نوار کنترل سرمایه و نقدینگی (`منفی ۱.۰۱ میلیارد تومان`) |
| **`SLIDE-11`** | `س. شریفی` | `۶۰ s` (`۱۶:۳۰–۱۷:۳۰`) | `[x]` | **3 Executive KPIs + 3-Pillar 6-Member Team Ownership (`>= 32px`)** |
| **`SLIDE-12`** | `س. شریفی` | `۳۰ s` (`۱۷:۳۰–۱۸:۰۰`) | `[x]` | **Pure Minimalist Editorial Stillness (Equilibrium Horizon SVG + Clean Contact)** |

---

## 4. Detailed Per-Slide Specifications & Verification Gates

### `SLIDE-01` — Cover (`[x]` Built & Verified — Option C)
- **Layout:** `.layout-cover` (Top bar w/ UT + ENG + `mirasa-mark.svg`; `.cover-center-stack` centered hero + pure-Persian subtitle + full-width `#cover-wave-canvas` horizon strip + single advisor/baseline footer line; team roster moved cleanly to `SLIDE-02`).
- **Font Sizes:** Hero `76px` (`Anjoman Black 900`), Subtitle `38px`, Inst header `34px/32px`, Advisor/Baseline `32px` (`.ltr-num` isolated `۱۴۰۵/۰۹/۱۲`).
- **Copy (Mirasa-Only, Minimal English):** Title `میله هوشمند میراسا`; Subtitle `ارزیابی فاز دوم | میراگر هوشمند تراشکاری طویل` (no `SAVD`, no `Mirasa` duplicate, no internal `Set B` code).
- **Dynamic Code:** `VisualEngine.startCoverWave()` animates a smooth pure single `#D55E00` sine wave on the left entering the centered anti-phase `#1C262D`/`#D98A36` tungsten core and decaying cleanly into a `#005A9C` calm line on the right at 60fps (matching `mirasa-mark.svg`, zero text clutter).
- **Footer:** Bottom-left logos hidden; bottom-right `س. شریفی • ۰۱ / ۱۲` visible.

### `SLIDE-02` — 4-Act Visual Story Arc (`[x]` Built & Verified — Pure Persian)
- **Layout:** `.story-arc-wrap` → `.story-arc-grid` (4 box-free vertical story columns with `5px` colored top bars and bottom hairline presenter attribution on pure `#FFFFFF`).
- **Font Sizes:** Title `56px` (`Anjoman Black 900`), Act numbers `۰۱`–`۰۴` (`46px`), Act titles (`38px`), Story summaries & presenter pairs (`32px`).
- **True Progressive Choreography (`Step 0` → `Step 4`):**
  1. `Step 0`: Title `مسیر ارائه میراسا` only.
  2. `Step 1` (`#005A9C`): `۰۱ · مسئله و فناوری` (`ساقی اسدی · امیرعلی نویدی`)
  3. `Step 2` (`#468BB9`): `۰۲ · بازار و رقابت` (`تهمینه ابویی · آناهیتا کاکاوند`)
  4. `Step 3` (`#D55E00`): `۰۳ · درآمد و سرمایه` (`آناهیتا کاکاوند · محمد بشارت`)
  5. `Step 4` (`#1B7A4A`): `۰۴ · جمع‌بندی و تیم` (`سینا شریفی (سرگروه)`)

### `SLIDE-03` — Section 1/9: Problem (`[x]` Built & Verified — Choreographed Option A)
- **Owner & Window:** `س. اسدی` (`مدیر محصول`) · `۰۱:۳۰–۰۴:۳۰` (`۱۸۰` ثانیه)
- **Layout & Positioning:** `.layout-split` (`43%` 5 zero-redundancy RTL bullets right / `54%` choreographed 2-layer `.visual-swap` left).
- **Typography:** Title `56px` (`Anjoman Black 900`); 5 bullets `40px` (`Anjoman 500`); Layer 2 hairline rows `>= 32px`; Canvas labels `28–30px` bold `Anjoman`; Persian numerals everywhere (`۶`, `۸`, `۶۴۰`, `۲.۱ میلیارد تومان`, footer `۰۳ / ۱۲`).
- **True Progressive Choreography (`Step 0` → `Step 8`, Zero Redundancy):**
  - `Step 0` (Slide Entry): Title `مسئله: چتر در تراشکاری طویل` only — clean blank canvas.
  - `Step 1`: Bullet 1 (`چتر در شفت‌های طویل (طول به قطر ≥ ۶)`) + Upper 2D lathe schematic: vertical turning bar perpendicular to horizontal `شفت پله‌دار` + live tailstock center, vibrating in the radial shaft direction (`↕`, parallel to bar axis).
  - `Step 2`: Bullet 2 (`شکست سریع اینسرت و افت صافی سطح`) + Upper schematic glides up while lower 2D `برش پایدار` vs `چتر بازتولیدی` comparison fades in.
  - `Step 3`: Bullet 3 (`کاهش اجباری عمق برش و بهره‌وری`).
  - `Step 4`: Concise bridge bullet (`نارسایی راه‌حل‌های فعلی در کارگاه`) + Layer 2 crossfade (`چرا راه‌حل‌های موجود پاسخگو نیستند؟` + Row 1 `پسیو وارداتی`).
  - `Step 5`: Layer 2 Row 2 (`پایشگر لرزش`).
  - `Step 6`: Layer 2 Row 3 (`فعال پیزو`).
  - `Step 7`: Layer 2 highlighted target (`خلأ بازار: میراگر تنظیم‌پذیر، مقاوم و ریالی`).
  - `Step 8`: Right transparency bullet (`.alert-item` `وضعیت فعلی: هنوز آزمایشگاهی نشده است`).
- **Done Checklist:**
  - [x] True `Step 0` title-only entry & `data-step` choreography in `deck.js` + `VisualEngine.onStep()`
  - [x] Zero cross-panel redundancy (removed duplicated bullets & redundant Canvas caption)
  - [x] Verified multi-step `1920×1080` screenshots (`Step 0`, `Step 1`, `Step 2`, `Step 8`)

### `SLIDE-04` — Section 2/9: Solution (`[x]` Built & Verified — 100% Persian + Step 0)
- **Layout:** `.layout-split` + choreographed 2-layer `.visual-swap` (Layer 1: 60fps Component-Name-Only Longitudinal Cutaway Canvas → Layer 2: 100% Persian Interactive 2-DOF FRF Tuner).
- **Font Sizes:** Title `56px` (`Anjoman Black 900`), Bullets `40px`, Controls `32px`, Canvas labels & ticks `28–30px` `Anjoman`; Persian numerals everywhere (`۲.۹۸۶`, `۸۰`, `۱۰,۰۰۰`, `۰.۷۵`, `۱۳۰–۲۱۰`, `۷۸.۲٪-`, `۴.۸×`, footer `ا. نویدی • ۰۴ / ۱۲`).
- **True Progressive Choreography (`Step 0` → `Step 6`, Zero Redundancy):**
  - `Step 0`: Title `راه‌حل: میراگر هوشمند میراسا` only.
  - `Step 1`: `هسته تنگستن ۲.۹۸۶ کیلوگرم (قطر ۸۰ م.م)` → highlights `هسته تنگستن` oscillating axially parallel to bar axis.
  - `Step 2`: `روغن سیلیکون ۱۰,۰۰۰ و آب‌بند الاستومری` → highlights `روغن سیلیکون و آب‌بند`.
  - `Step 3`: `لقی ۰.۷۵ میلی‌متر تفلونی، ایمنی ≥ ۱.۵` → highlights `بوش راهنما`.
  - `Step 4`: `تنظیم ۱۳۰ تا ۲۱۰ هرتز با پیچ پیش‌بار` → highlights `پیچ پیش‌بار` with axial pushrod animation.
  - `Step 5`: `حسگر فلنج عقبی با پالایش بسامدی` → highlights `شتاب‌سنج عقبی` with sensing arc pulses.
  - `Step 6`: `پیش‌بینی مدل: افت ۷۸.۲٪ و ۴.۸× عمق` → swaps cleanly to the 100% Persian `savd_model.py` FRF Tuner (`بدون میراگر (۶.۰۶)` vs `میراسا (۱.۳۲)`, `نقطه بهینه` button, `افت دامنه پیک: ۷۸.۲٪`).

### `SLIDE-05` — Section 3/9: Customer & Buying Triad (`[x]` Built & Verified — Option A)
- **Owner & Window:** `ت. ابویی` (`مدیر بازاریابی`) · `۰۷:۳۰–۰۹:۰۰` (`۹۰` ثانیه)
- **Layout & Positioning:** `.triad-layout` (3 box-free columns `1fr 1fr 1fr` w/ `5px` top accent bar + aligned 3-column bottom go-to-market strip separated by `1px` hairlines).
- **Typography:** Title `56px` (`Anjoman Black 900`); Role heading `40px`; Who/Need/Label `32px`; Takeaway value `34px`; 100% Persian prose & numerals (`ت. ابویی • ۰۵ / ۱۲`).
- **True Progressive Choreography (`Step 0` → `Step 6`):**
  - `Step 0`: Title `مشتری هدف و سه‌گانه خرید` only.
  - `Step 1` (`#468BB9`): **استفاده‌کننده** — `اپراتور و سرپرست کارگاه` · `تنظیم ساده و دوام زیر کولانت`
  - `Step 2` (`#D55E00`): **خریدار** — `واحد تدارکات و بازرگانی` · `قیمت ریالی و تامین بی‌تحریم`
  - `Step 3` (`#1B7A4A`): **تصمیم‌گیر** — `مدیر تولید یا مالک کارگاه` · `کاهش ضایعات و بازگشت سرمایه`
  - `Steps 4 → 6`: `اولویت ورود: کارگاه‌های چابک سنگین` → `انگیزه پرداخت: کاهش ضایعات و توقف` → `مانع اصلی: نیاز به دمو مقایسه‌ای` (`#D55E00`)
- **Done Checklist:**
  - [x] Build `.triad-layout` in `index.html` & `style.css` (`>= 32px`, zero boxes, 100% Persian)
  - [x] Verify progressive `Step 0` → `Step 6` reveal & `1920×1080` screenshots (`Step 0`, `Step 3`, `Step 6`)
  - [x] Set `status: 'built'` in `slides-config.js`

### `SLIDE-06` — Section 4/9: Market Evidence & Sizing (`[x]` Built & Verified — Option A Pure Persian)
- **Owner & Window:** `ت. ابویی` (`مدیر بازاریابی`) · `۰۹:۰۰–۱۰:۳۰` (`۹۰` ثانیه)
- **Layout & Positioning:** `.layout-split` (`43%` 5 pure-Persian volume/evidence bullets right / `54%` 100% pure-Persian step-animated grouped bar Canvas left — zero Toman duplication across panels).
- **Typography:** Title `56px` (`Anjoman Black 900`); 5 bullets `40px`; Canvas ticks/labels `26–30px` `Anjoman`; Persian numerals everywhere (`۸۰`, `۲۸۰`, `۴۰`, `۷۰`, `۸`, `۳۰`, `۵۶۱`, `۰`, `۵۰`, `۱۱۰.۴`, `۴۷۶`, `۵۵.۲`, `۲۳۸`, `۱۱`, `۵۱`, footer `ت. ابویی • ۰۶ / ۱۲`).
- **True Progressive Choreography (`Step 0` → `Step 5`, Zero Redundancy):**
  1. `Step 0`: Title `شواهد و اندازه بازار ایران` only.
  2. `Step 1`: `بازار کل: ۸۰ تا ۲۸۰ میله سالانه` + Canvas `بازار کل` bars (`۱۱۰.۴` / `۴۷۶` م.ت).
  3. `Step 2`: `بازار در دسترس: ۴۰ تا ۷۰ کارگاه طویل` + Canvas `بازار در دسترس` bars (`۵۵.۲` / `۲۳۸` م.ت).
  4. `Step 3`: `سهم سه‌ساله: ۸ تا ۳۰ میله تجمعی` + Canvas `سهم سه‌ساله` bars (`۱۱` / `۵۱` م.ت).
  5. `Step 4`: `مبنای پایین‌به‌بالا: ۵۶۱ کارگاه رنتک`
  6. `Step 5` (`.alert-item`): `مصاحبه میدانی: ۰ از ۵۰ تکمیل‌شده` (`#D55E00` honesty alert)
- **Done Checklist:**
  - [x] Build `SLIDE-06` in `index.html`, `style.css` & `startMarketChart()` in `visuals.js` (100% pure Persian, zero English)
  - [x] Confirm `۰ از ۵۰` honesty bullet stands out in `#D55E00`
  - [x] Set `status: 'built'` in `slides-config.js` & verify `1920×1080` screenshots (`Step 0`, `Step 1`, `Step 5`)

### `SLIDE-07` — Section 5/9: Competitors & Advantage Matrix (`[x]` Built & Verified — Option A Pure Persian)
- **Owner & Window:** `آ. کاکاوند` (`توسعه کسب‌وکار`) · `۱۰:۳۰–۱۲:۰۵` (`۹۵` ثانیه)
- **Layout & Positioning:** `.matrix-wrap` → `.matrix-table` (Full-width Booktabs matrix, zero vertical borders, continuous `#F1F6FA` `#005A9C`-topped `میراسا` column).
- **Typography:** Title `56px` (`Anjoman Black 900`); Table header `33px`; All body cells `32px` (`var(--fs-min)`); Persian numerals everywhere (`۱.۳۸`, `۱.۷`, `۲.۱+` میلیارد تومان، `۱۳۰`, `۲۱۰`, `۶۰`, `۲×`, footer `آ. کاکاوند • ۰۷ / ۱۲`).
- **True Progressive Choreography (`Step 0` → `Step 5`, 100% Pure Persian):**
  1. `Step 0`: Title `مقایسه رقبا و مزیت رقابتی` only.
  2. `Step 1`: Table Header + Row 1 (`قیمت`).
  3. `Step 2`: Row 2 (`کارایی`).
  4. `Step 3`: Row 3 (`خدمات`).
  5. `Step 4`: Row 4 (`دسترسی`).
  6. `Step 5`: Row 5 (`محدودیت` — `تست کارگاهی نشده` in `#D55E00`).
- **Done Checklist:**
  - [x] Build `.matrix-table` in `index.html` & `style.css` (100% pure Persian, zero English, `>= 32px`)
  - [x] Verify row-by-row progressive reveal (`Step 0`, `Step 1`, `Step 5`) and zero overflow at `1920×1080`
  - [x] Set `status: 'built'` in `slides-config.js` & push to `feat/pitch-deck-html`

### `SLIDE-08` — Section 6/9: Initial Revenue Model & COGS (`[x]` Built & Verified — Option A Pure Persian)
- **Owner & Window:** `آ. کاکاوند` (`توسعه کسب‌وکار`) · `۱۲:۰۵–۱۳:۳۰` (`۸۵` ثانیه)
- **Layout & Positioning:** `.layout-split` (`43%` 5 pure-Persian revenue/cashflow bullets right / `54%` `.cogs-panel` w/ step-animated 2-bar stacked Canvas + `.cogs-margin-bar` left, zero cross-panel redundancy).
- **Typography:** Title `56px` (`Anjoman Black 900`); 5 bullets `40px`; Margin bar `32px`; Canvas labels `26–32px` `Anjoman`; explicit `میلیارد تومان` / `میلیون تومان` units; Persian numerals everywhere (`۱.۳۸`, `۱.۷`, `۱۰`, `۴۰٪`, `۶۰٪`, `۴`, `۲`, `۹۲۵`, `۴۸۵`, `−۴۷.۵٪`, `۳۰٪`, `۶۱.۸٪`, footer `آ. کاکاوند • ۰۸ / ۱۲`).
- **True Progressive Choreography (`Step 0` → `Step 6`, Zero Redundancy):**
  1. `Step 0`: Title `مدل اولیه درآمد و بهای تمام‌شده` only.
  2. `Step 1`: `فروش مستقیم: ۱.۳۸ میلیارد تومان` + Canvas Bar 1 (`مبنای واردات کامل: ۹۲۵ میلیون تومان`).
  3. `Step 2`: `نرخ لیست کانال: ۱.۷ میلیارد تومان`
  4. `Step 3`: `نخستین درآمد: ماه ۱۰ (فاز سوم)`
  5. `Step 4`: `وصول: ۴۰٪ پیش‌پرداخت، ۶۰٪ تحویل`
  6. `Step 5`: `سربه‌سر عملیاتی: ۴ میله (۲ میله بومی)`
  7. `Step 6`: Canvas Bar 2 (`پس از بومی‌سازی: ۴۸۵ میلیون تومان`) + arrow `−۴۷.۵٪` + bottom strip `حاشیه سود فروش مستقیم: ۳۰٪ ← ۶۱.۸٪`
- **Done Checklist:**
  - [x] Build `SLIDE-08` in `index.html`, `style.css` & `startCogsChart()` in `visuals.js` (100% pure Persian, explicit units)
  - [x] Verify `−۴۷.۵٪` callout, `۶۱.۸٪` margin strip & zero collision across `Step 0`, `Step 1`, `Step 6` at `1920×1080`
  - [x] Set `status: 'built'` in `slides-config.js` & push to `feat/pitch-deck-html`

### `SLIDE-09` — Section 7/9: Capital Need & Use of Funds (`[x]` Built & Verified — Option A Pure Persian)
- **Owner & Window:** `م. بشارت` (`مدیر عملیات`) · `۱۳:۳۰–۱۵:۰۵` (`۹۵` ثانیه)
- **Layout & Positioning:** `.layout-split` (`43%` 5 pure-Persian bullets right / `54%` `.budget-panel` w/ Hero `۴.۲۱ میلیارد تومان`, animated stacked allocation bar Canvas, 2×2 legend, and Phase 1 / Phase 2 tranches left — zero cross-panel redundancy).
- **Typography:** Title `56px` (`Anjoman Black 900`); Hero ask `56px`; Tranche values `36px`; Bullets `40px`; Legend/Labels `32px`; explicit `میلیارد تومان` / `میلیون تومان` units; Persian numerals everywhere (`۴.۲۱`, `۳.۵۱`, `۵.۶۸`, `۹۹`, `۴۲`, `۷۰۲`, `۴۲۰`, `۸۲`, `۹۱۰`, `۳.۳۰`, `۷۱٪`, `۱۷٪`, `۱۰٪`, footer `م. بشارت • ۰۹ / ۱۲`).
- **True Progressive Choreography (`Step 0` → `Step 6`, Zero Redundancy):**
  1. `Step 0`: Title `نیاز سرمایه و محل مصرف` only.
  2. `Step 1`: `هزینه مستقیم نقدی: ۳.۵۱ میلیارد تومان` + Hero `۴.۲۱ میلیارد تومان` + animated allocation bar + 2×2 legend.
  3. `Step 2`: `اهرم آزمایشگاه دانشگاه: ۵.۶۸ میلیارد تومان` (`#1B7A4A`).
  4. `Step 3`: `مشارکت غیرنقدی تیم: ۹۹ میلیون تومان`.
  5. `Step 4`: `بازاریابی ۹ماهه: صفر (۴۲ میلیون در فاز ۳)` (`#D55E00`).
  6. `Step 5`: `قالب آب‌بند لاستیکی: خارج از بودجه پایه` (`#D55E00`).
  7. `Step 6`: Phase 1 (`۹۱۰ میلیون تومان`) vs Phase 2 (`۳.۳۰ میلیارد تومان`) tranche callout strip.
- **Done Checklist:**
  - [x] Build `SLIDE-09` in `index.html`, `style.css` & `startBudgetChart()` in `visuals.js` (100% pure Persian, explicit units)
  - [x] Confirm `بازاریابی ۹ماهه: صفر` and `قالب آب‌بند لاستیکی: خارج از بودجه پایه` stand out cleanly
  - [x] Set `status: 'built'` in `slides-config.js` & verify `1920×1080` screenshots (`Step 0`, `Step 1`, `Step 6`)

### `SLIDE-10` — Section 8/9: Roadmap & Control Gates (`[x]` Built & Verified — Option A Pure Persian)
- **Owner & Window:** `م. بشارت` (`مدیر عملیات`) · `۱۵:۰۵–۱۶:۳۰` (`۸۵` ثانیه)
- **Layout & Positioning:** `.roadmap-layout` (Full-width 4-stage RTL horizontal timeline w/ progressive progress rail + 2-column bottom guardrail strip).
- **Typography:** Title `56px` (`Anjoman Black 900`); Stage titles `35px`; Values & guardrail values `34px`; Periods, badges & descriptions `32px`; explicit `میلیون تومان` / `میلیارد تومان` units; Persian numerals everywhere (`۱–۳`, `۴–۵`, `۶–۹`, `۱۰`, `۹۱۰`, `۳.۳۰`, `۱۱.۴۴`, `منفی ۱.۰۱`, `۴۰٪`, footer `م. بشارت • ۱۰ / ۱۲`).
- **True Progressive Choreography (`Step 0` → `Step 5`, 100% Pure Persian):**
  1. `Step 0`: Title `نقشه راه و گیت‌های کنترلی` only.
  2. `Step 1`: Track rail (`۲۲٪`) + Stage 1 (`ماه ۱ تا ۳ · گیت ۱` — `۹۱۰ میلیون تومان`).
  3. `Step 2`: Track rail (`۵۰٪`) + Stage 2 (`ماه ۴ تا ۵` — `۲ مهندسی + ۱ صنعتی`).
  4. `Step 3`: Track rail (`۷۷٪`) + Stage 3 (`ماه ۶ تا ۹ · گیت ۲` — `۳.۳۰ میلیارد تومان`).
  5. `Step 4`: Track rail (`۱۰۰٪`) + Stage 4 (`ماه ۱۰ به بعد · فاز ۳` — `۱۱.۴۴ میلیارد تومان`).
  6. `Step 5`: Bottom 2-column guardrail strip (`دروازه ایمنی سرمایه` + `کنترل نقدینگی سال اول: منفی ۱.۰۱ میلیارد تومان`).
- **Done Checklist:**
  - [x] Build `.roadmap-layout` in `index.html`, `style.css` & `visuals.js` (`>= 32px`, zero overlap, 100% Pure Persian)
  - [x] Verify `Step 0`, `Step 1`, `Step 5` screenshots at `1920×1080`
  - [x] Set `status: 'built'` in `slides-config.js` & push to `feat/pitch-deck-html`

### `SLIDE-11` — Section 9/9: Executive Synthesis & Team Ownership (`[x]` Built & Verified — Pure Persian)
- **Owner & Window:** `س. شریفی` (`مدیرعامل`) · `۱۶:۳۰–۱۷:۳۰` (`۶۰` ثانیه)
- **Layout & Positioning:** `.exec-team-layout` (Top 3 Executive Investment KPIs + Bottom 3-Pillar 6-Member Team Ownership Grid w/ UT student IDs & deliverables, eliminating table duplication with `SLIDE-02`).
- **Typography:** Title `56px` (`Anjoman Black 900`); KPIs `54px` (`46px` for `۹۱۰ میلیون تومان`); Pillar headings `35px`; Member names, roles, IDs & tasks `32px` (`var(--fs-min)`); Persian numerals everywhere (`۷۸.۲٪`, `۴۷.۵٪`, `۹۱۰`, `۸۱۰۶۰۳۲۶۴`, `۸۱۰۶۰۳۳۱۹`, `۸۱۰۶۰۲۲۷۹`, `۸۱۰۶۰۳۲۱۱`, `۸۱۰۶۰۳۲۰۴`, `۸۱۰۶۰۳۲۹۱`, footer `س. شریفی • ۱۱ / ۱۲`).
- **True Progressive Choreography (`Step 0` → `Step 6`, 100% Pure Persian):**
  1. `Step 0`: Title `جمع‌بندی و مالکیت تیم بنیان‌گذار` only.
  2. `Step 1` → `Step 3`: Top 3 KPIs (`۷۸.۲٪` افت دامنه، `۴۷.۵٪` کاهش بهای تمام‌شده، `۹۱۰ میلیون تومان` فاز ۱).
  3. `Step 4` → `Step 6`: Bottom 3-Pillar Team Ownership columns (`راهبری و عملیات`، `فنی و محصول`، `بازار و فروش`).
- **Done Checklist:**
  - [x] Build `.exec-team-layout` in `index.html` & `style.css` (`>= 32px`, zero table duplication, 100% Pure Persian)
  - [x] Verify every student ID matches `Mirasa_Guidelines.md` §4 (`۸۱۰۶۰...`)
  - [x] Set `status: 'built'` in `slides-config.js` & verify `1920×1080` screenshots (`Step 3`, `Step 6`)

### `SLIDE-12` — Closing (`[x]` Built & Verified — Pure Minimalist Stillness)
- **Layout:** `.layout-closing` centered `.closing-stage` (`76px Anjoman Black 900` title `با سپاس از توجه شما`, `38px` blue subtitle `آماده پاسخ‌گویی به پرسش‌های شما`, centered inline Mirasa Equilibrium Horizon SVG echoing `SLIDE-01`'s damping core brought to stillness, and clean `32px` `Inter` contact email `sharifi.s@ut.ac.ir`).
- **Footer:** Continuous quiet slate-grey bottom-left logos (`hideLogos: false`) and bottom-right `س. شریفی • ۱۲ / ۱۲` (`hideFooter: false`) for clean symmetry with `SLIDE-02`..`SLIDE-11`.
