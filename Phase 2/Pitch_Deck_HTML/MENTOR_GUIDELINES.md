# Mirasa (میراسا) — Master Mentor Guidelines & Non-Regression Standard

> **Authority:** Mandatory pitch-deck and delivery standard consolidating **all feedback from the `2026-12-19` mentor session** (`Startup Comments/`: 3 voice notes, 2 BMC templates, `Plant X` v1 & v2 decks, and 19 live comments) together with **Sina Sharifi's explicit overrides**. Every future agent or contributor editing [`Phase 2/Pitch_Deck_HTML/`](./), related financial/market documents, or rehearsing the defense **must** read and obey this file before making changes.

**Canonical Deck:** `Phase 2/Pitch_Deck_HTML/presentation/index.html` (`13` slides, `1920×1080`, pure `#FFFFFF` white mode)  
**Preview PDF:** `Mirasa_Pitch_Deck_Ph2.pdf` (preview only — HTML is the Single Source of Truth; `.pptx` is retired/removed)  
**Synced Financial Baseline:** `4,640.14 MT` 9-month cash ask (`Ph1: 985.34 MT` + `Ph2: 3,654.81 MT`; `20% COO` reserve `773.16 MT`; Economic NRE `4,757.42 MT`; Phase 3 Pilot-10 `11,547.03 MT`; FX `299,700 Toman/USD`) — live in [`../Deliverables/Financials/Financials.xlsx`](../Deliverables/Financials/Financials.xlsx)  
**Brand Slogan:** **«تراشکاری پایدار، دقیق و بدون چتر»**

---

## 1. Non-Negotiable Slide & Content Directives (14 Rules + Overrides)

| # | Directive | Mandatory Rule | Regression Ban |
| :-: | :--- | :--- | :--- |
| 1 | **Hidden Presenter Names & Spoken Handoffs** | **Zero** presenter names on `SLIDE-01` through `SLIDE-12` or the bottom footer (no `#speaker-badge`, no `.arc-who`). **All 6 names + official roles (+ student IDs)** appear **exclusively on `SLIDE-13` (last slide)**. Every speaker names the next presenter aloud at the end of their slot (per Presenter HUD `notes` in `slides-config.js`). | Never re-add speaker badges, section-header names, or slide-2 name lists. |
| 2 | **Branding & Logo Placement** | **Remove** the Mirasa mark from the bottom-left footer (`#deck-logos`). Place a **large, full-color, mark-only** `mirasa-mark.svg` (original colors: `#202b32`, `#468bb9`, `#d98a36`, `#f2f4f5`, zero filters) at the **top-left** of slides `01–12` (`168px` cover, `92px` content); on `SLIDE-13`, reposition `mirasa-mark.svg` (`92px`, zero filters) to the **center** inside a minimalist damped-wave-to-calm centerpiece matching `SLIDE-01` (per Sina's `2026-12-20` override). **Keep UT and Faculty of Engineering emblems untouched** (top-right on Cover, bottom-left on content slides). | Never grayscale, recolor, shrink, or add wordmark text to `mirasa-mark.svg`; never drop UT/ENG emblems. |
| 3 | **Industrial Visuals & No Slide Split** | Keep `SLIDE-03` and `SLIDE-04` **unsplit** in HTML (multi-layer step swaps; `@media print` stacks dual preview). Show rich industrial machining & cutaway/exploded hardware visuals using clearly labeled AI concept renders carrying the visible caption **«تصویرسازی مفهومی هوش مصنوعی (پیش از ساخت CAD / نمونه فیزیکی)»**. Prompts & verified YouTube refs (`Sandvik`, `MAQ`) live in [`MEDIA_AND_PROMPTS_GUIDE.md`](./MEDIA_AND_PROMPTS_GUIDE.md). | Never claim an AI concept render is a machined/tested prototype; never split `SLIDE-04` unless Sina explicitly changes this rule. |
| 4 | **Named Global Competitors** | Explicitly name global competitors on `SLIDE-03` & `SLIDE-07`: **`Sandvik` (سندویک)**, **`Seco` (سکو)**, **`ISCAR` (ایسکار)**, **`Kennametal` (کنامتال)**, **`MAQ` (ماک)**, and **`PZT Systems`**. | Never revert to anonymous labels like «پسیو وارداتی» or «تنظیم‌پذیر وارداتی». |
| 5 | **Explicit `B2B` & `B2C` Sales Framing** | `SLIDE-05` must explicitly distinguish **`B2B`** (primary heavy-industrial contract sales, A/B demos, official invoice, 40% advance, periodic service) from **`B2C` / quasi-`B2C`** (clarifying Ø80 is not a consumer commodity; online/direct micro-channel applies only to spare parts, seal kits & single-owner workshops). | Never omit `B2B` / `B2C` terminology from the sales method. |
| 6 | **Geographic Market Narrowing** | `SLIDE-06` must narrow Year-1/2 entry beachhead explicitly to **Tehran & Alborz** (`~35–40%` target ≈ **`14–28` agile shops** in Shamsabad, Chahardangeh, Shahr-e Qods, Fardis), transparently anchored on `Rentech 561` + Ministry of Industry (`~17%` total Iran manufacturing concentration) and flagged as **preliminary estimate (`0/50` interviews)**. Mark `Isfahan`, `Arak`, `Ahvaz` as Phase 3+ expansion. | Never fabricate fake city-level counts attributed to Rentech; never present Iran-wide TAM without the beachhead focus. |
| 7 | **Defined After-Sales Package** | `SLIDE-08` must present concrete after-sales terms aligned with the `3%` `WARR_RES` reserve: **`12-mo` mechanical warranty** (body & seals), **`6-mo` paid periodic service** (`Viton/FKM` ring swap, `PDMS` refill, `FRF` recalibration), **`24h` online / `72h` Tehran–Alborz on-site SLA**, and **free operator training + standard seal kit**. | Never collapse after-sales back to a vague 3-word phrase. |
| 8 | **Swapped Slide Order + Gantt Chart** | Execution **precedes** the financial ask: **`SLIDE-09` (Roadmap & Visual RTL Gantt Chart)** → **`SLIDE-10` (Cost Breakdown Table & Allocation Bar)** → **`SLIDE-11` (Funding Structure, Investor Offer & Unit Economics)**. Gantt spans `م۱–م۹` + `م۱۰+` with explicit **Gate 1 (`م۳`)** and **Gate 2 (`م۹`)**, clear Phase 1 vs. Phase 2 (`م۴–م۹`) spans, and Phase 3 (`11.55 B`) strictly past Gate 2. | Never swap ask back before roadmap; never drop the Gantt chart; never bleed Phase 3 across Gate 2. |
| 9 | **Financial Transparency + Visual Creativity** | `SLIDE-10` pairs a **7-row + Subtotal + Total** cost breakdown table (`Hamilton`-exact shares summing to `100.0%`) with creative visuals (Hero KPI strip, tranche pills, animated 7-slice allocation bar). `SLIDE-11` pairs a Funding Ring Donut, Phase 3 leverage bar (`48%` customer advance / `52%` knowledge-based facility = `100%`), funding table, deal card, and Unit Economics strip. | Never collapse machining, payroll, lab tests, and ads into one lumped bar; never strip all visuals into a dry spreadsheet wall. |
| 10 | **Zero Free UT Lab (`Row 5`)** | Completely **delete** the unconfirmed **`5.68 B` (`5,676.32 MT`) free University of Tehran lab** leverage claim from all active slides, docs, and `Financials.xlsx`. Price all `49` Ph1+2 lab hrs (`5` Ph1 + `44` Ph2) and `25` Ph3 lab hrs at the commercial/LabsNet rate (**`4.50 MT/hr`**): **`281.49 MT`** (`Ph1+2`) and **`134.70 MT`** (`Ph3`). | Never re-introduce UT lab as free Capex savings anywhere without a signed formal agreement. |
| 11 | **9-Month Advertising Budget (`Row 6`)** | Include concrete **`180.00 MT`** 9-month B2B marketing & demo budget (`45 MT` Ph1 content/brochure + `135 MT` Ph2: `55` digital + `60` expo/3 A/B demos + `20` ABM) inside `Row 6` of `SLIDE-10` and `SLIDE-09` Gantt. Phase 3 keeps `41.63 MT` (`OHD-010`). | Never revert Row 6 to `0.00 MT`. |
| 12 | **Investor Offer & Return (`SLIDE-11`)** | Explicitly state what the investor receives: **`25%` Preferred Seed Equity** for **`4.64 B Toman`** (`Pre-money: 13.92 B` / `Post-money: 18.56 B`), milestone-gated (`Ph1 → Gate 1 → Ph2`), with conditional illustrative 3-year localized base return (**`~2.33×` MOIC**: `2.71 B` surplus share + `8.11 B` equity value at `4×` Y3 EBITDA, explicitly marked **non-guaranteed**). | Never present an investment ask without clear deal terms, equity/valuation, and explicit conditional disclaimer. |
| 13 | **9-Block BMC (`SLIDE-12`) & Merged Closing/Team (`SLIDE-13`)** | Follow `Startup Comments/photo_2026-12-19_21-24-38.jpg` Osterwalder RTL layout for `SLIDE-12` (fixing the template's `Customet Segment` typo). Merge Thank You + Slogan + **centered minimalist damped-wave-to-calm Mirasa centerpiece** + **all 6 founder names, official roles & UT emails (replacing student IDs; standalone bottom CEO email removed per Sina's `2026-12-20` override)** onto `SLIDE-13`. | Never split names back onto earlier slides; never re-introduce the `Customet Segment` typo. |
| 14 | **Slogan, Spelling, Email & Format Overrides** | Add **slogan only**: **«تراشکاری پایدار، دقیق و بدون چتر»** (`SLIDE-01` & `SLIDE-13`); **postpone** A5 brochure, letterhead, and business cards (`audio_...58.ogg`). Tahmineh's surname is strictly **`ابویی`** (never `ابوعلی`). **Keep `sharifi.s@ut.ac.ir` for Sina on `SLIDE-13`** (alongside the other 5 founders' UT emails, replacing SIDs). Maintain HTML as SSOT (`.pptx` retired/removed). | Never alter `sharifi.s@ut.ac.ir` on `SLIDE-13`, never write `ابوعلی`, never recreate `.pptx`. |

---

## 2. Live Stage Delivery Coaching (5 Non-Slide Mentor Rules)

All cues live inside the RTL Persian Presenter HUD (`H` key, `slides-config.js`) and [`01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md §3`](./01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md):

| Presenter / Group | Mentor Feedback | Actionable Coaching Rule |
| :--- | :--- | :--- |
| **همه اعضا (Entire Team)** | «همه هیجانی‌تر صحبت کنن» | Open every slide with visible energy, warm eye contact with the jury (never read from the TV), smile on handoffs, and hold a **1-second deliberate pause** on every bold headline KPI. |
| **سینا شریفی (`CEO`)** | «صحبت سینا پرانرژی‌تر» | Deliver the opening hook and slogan *«تراشکاری پایدار، دقیق و بدون چتر»* with louder projection, open posture, varied pitch, and proud conviction during the `SLIDE-13` team intro. |
| **ساقی اسدی (`CPO`)** | «ارائه ساقی یکنواخته، عامیانه‌تر باشه» | Ditch textbook phrasing on `SLIDE-03`. Use vivid, conversational shop-floor storytelling (screeching tool, snapped insert, angry foreman), ask one rhetorical question, and break vocal cadence. |
| **تهمینه ابویی (`CMO`)** | «تهمینه بیش از حد هیجانی صحبت می‌کنه» | Dial energy down **~20–25%** into calm, grounded executive authority on `SLIDE-05` & `SLIDE-06` (`~120–130 wpm`, lower breath support, steady pause after `TAM/SAM/SOM` and `۰ از ۵۰`). |
| **محمد بشارت (`COO`)** | «محمد تمرین بیشتر و کار کردن روی کلمات» | Drill `SLIDE-09..11` **5× aloud with a stopwatch**. Articulate every financial figure and key term cleanly (`چهار هزار و ششصد و چهل`, `دویست و هشتاد و یک`, `صد و هشتاد`, `بیست و پنج درصد سهام`, `پیش‌پرداخت`, `نقطه سربه‌سر`) with zero filler words (`امم`/`خب`). |

---

## 3. 65-Inch TV @ 7-Meter Readability, Cleanliness & Animation Standards

### 3.1 Physical Viewing Optics (Why Current `16.5–25 px` Text Fails at 7 m)
- **65-inch `16:9` panel dimensions:** Width `= 1,439 mm` (`56.6 in`), **Height `H = 809 mm` (`31.9 in`)**.
- **On a `1920×1080` HTML stage:** `1 CSS px = 809 / 1080 = 0.749 mm` on screen.
- **At `7 m` viewing distance (`7,000 mm = 8.65H`):** Beyond standard AVIXA `6H` analytical viewing distance. At `7 m`:
  - `16.5 px` ≈ `12.4 mm` cap-block height → **`0.10°` visual angle** *(unreadable for most eyes!)*
  - `21 px` ≈ `15.7 mm` → **`0.13°`** *(straining!)*
  - **`28 px` ≈ `21.0 mm` → `0.17°`** *(bare minimum legible secondary label / footnote)*
  - **`34 px` ≈ `25.5 mm` → `0.21°`** *(comfortable body / bullet / table-cell target)*
  - **`56–88 px` ≈ `42–66 mm` → `0.34°–0.54°`** *(effortless title / hero KPI anchor)*

### 3.2 Refinement Targets (Apply Slide-by-Slide via [`SLIDE_REFINEMENT_CHECKLIST.md`](./SLIDE_REFINEMENT_CHECKLIST.md))
1. **Optical Floor:** **Hard minimum `>= 28–30 px`** for *any* text meant to be read by the jury (`>= 26 px` only for tiny secondary legal/source badges if unavoidable); **primary body, bullets & core table cells `34–42 px`**; **slide titles `56–64 px`**; **hero KPIs `64–96 px`**.
2. **Word Budget & Zero Clutter:** Target **`<= 55–75` words** on narrative slides (`S01–S08`, `S13`) and **`<= 110–130` words** on structured slides (`S09–S12`) via progressive disclosure, crisp `3–5` word labels, and moving prose explanations into Presenter HUD notes instead of cramming sentences onto slides.
3. **Glare-Proof Contrast:** Maintain **WCAG AAA (`>= 7:1`)** for all body/table ink (`#141c22`–`#1c262d` on pure `#FFFFFF`). Avoid pale gray text on tinted pills under bright classroom lighting.
4. **Strokes & Whitespace:** Chart/diagram strokes **`>= 2.5 px`**, hairlines crisp (`#cfd9e0`), **open whitespace `>= 25%`** per slide.
5. **Smooth, Purposeful, Creative Interactive Animations:**
   - Animate **only GPU-composited properties** (`transform`, `opacity`, `clip-path`) at 60 fps.
   - Use unified physical easing: **`cubic-bezier(0.22, 1, 0.36, 1)`** (firm damped-settle feel echoing Mirasa's physics — zero bouncy gimmicks!).
   - Tie motion to storytelling: damped wave settling on Cover, horizontal wipe on Gantt bars, row-to-slice spotlight sync on Cost Table, ring sweep + count-up on Investor KPIs, progressive cluster zoom/spotlight on BMC, smooth crossfade between schematic/AI concept/FRF curve.
   - **Mandatory Print Parity:** Every animation must degrade instantaneously to a clean, fully visible static frame under `?all=1` and `@media print`.
6. **BiDi & Numeral Hygiene:** Follow [`02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md §1.7`](./02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md): Persian `تا` instead of en-dash `–` in ranges, Persian words (`حداقل`, `حداکثر`) or complete `<span dir="ltr">` expressions instead of bare `≥`/`≤` inside RTL, RLMs around `۶ / ۱۲`, and RTL arrows (`۹۲۵ ← ۴۸۵`) without `dir="ltr"`. **Never use `م.ت` on slides** — always spell out **`میلیارد تومان`** / **`میلیارد`** for figures **`>= 1,000` million Toman** (e.g., `۴.۶۴ میلیارد تومان`, `۳.۶۵ میلیارد`, `۳.۰۱ میلیارد`) and **`میلیون تومان`** / **`میلیون`** only for figures `< 1,000` million (`۹۸۵.۳ میلیون`, `۷۷۳.۲ میلیون`, `۲۸۱.۵ میلیون`, per Sina's `2026-12-20` rule). On slides, frame lab tests positively under commercial rates (`تعرفه آزاد`) without saying the team lacks University lab access.

---

## 4. 12-Point Anti-Regression Gate (Run After Editing Any Slide)

Before marking any slide refined in [`SLIDE_REFINEMENT_CHECKLIST.md`](./SLIDE_REFINEMENT_CHECKLIST.md):
- [ ] **1.** Zero speaker names on `SLIDE-01..12` or footer; all 6 names/roles (+ `ابویی`) only on `SLIDE-13`.
- [ ] **2.** Large full-color mark-only `mirasa-mark.svg` top-left; UT/ENG bottom-left only; zero filters on Mirasa logo.
- [ ] **3.** AI concept renders explicitly labeled conceptual (`تصویرسازی مفهومی هوش مصنوعی...`).
- [ ] **4.** Zero unconfirmed `5.68 B` / free UT lab claims anywhere; Row 5 = commercial lab (`281.49 MT`), Row 6 = 9-mo ads (`180.00 MT`).
- [ ] **5.** Exact numerical sync with [`../Deliverables/Financials/Financials.xlsx`](../Deliverables/Financials/Financials.xlsx) (`4,640.14 MT` = `985.34` Ph1 + `3,654.81` Ph2; Economic NRE `4,757.42 MT`; Ph3 `11,547.03 MT`; `25%` equity; `2.33×` conditional MOIC).
- [ ] **6.** All 6 founders' UT emails (`sharifi.s@ut.ac.ir` for Sina, replacing SIDs; no standalone bottom email) on `SLIDE-13`; slogan «تراشکاری پایدار، دقیق و بدون چتر» intact on `S01` & `S13`.
- [ ] **7.** All jury-facing text meets the **65" TV @ 7m optical floor (`>= 28–30 px`, target `34+ px`)** with zero clipping/overflow at `1920×1080`.
- [ ] **8.** Zero BiDi inversions (`≥`, `≤`, `–`, `/`, `←`, `+` checked visually in rendered PNG).
- [ ] **9.** Smooth GPU-composited animation tested forward (`←`) and backward (`→`) with zero jitter/layout shift.
- [ ] **10.** Presenter HUD (`H` key) notes stay RTL Persian, unclipped, with accurate timing & spoken handoff naming the next speaker.
- [ ] **11.** `Mirasa_Pitch_Deck_Ph2.pdf` re-exported (`13` pages, `960×540 pts`), visually inspected via PNG rasterization.
- [ ] **12.** `node --check` passes on JS, zero console/image errors in headless Chrome, checklist updated, and pushed cleanly via `github-sync`.
