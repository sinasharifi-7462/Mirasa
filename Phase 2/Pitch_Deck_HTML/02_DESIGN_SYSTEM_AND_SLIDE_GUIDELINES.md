# Mirasa (میراسا) — Design System & Slide Guidelines (Updated 13-Slide Standard)

**Synced Revision:** `2026-12-20` (post-mentor feedback + user explicit overrides + live `Financials.xlsx` sync)  
**Mandatory Companion Docs:** [`MENTOR_GUIDELINES.md`](./MENTOR_GUIDELINES.md) (non-regression rules) · [`SLIDE_REFINEMENT_CHECKLIST.md`](./SLIDE_REFINEMENT_CHECKLIST.md) (slide-by-slide 65" TV @ 7m refinement tracker)  
**Canvas:** Pure `#FFFFFF` White Mode | `1920×1080` Stage | `Anjoman` Local OpenType (`400–900`) + `Inter` / `JetBrains Mono`

---

## 1. Updated Non-Negotiable Visual & Governance Rules

1. **Pure White `#FFFFFF` Canvas & Clean Editorial Hierarchy:**
   - Every slide background, Canvas plot, and 3D concept render sits cleanly on `#FFFFFF`.
   - Zero drop-shadow clutter, zero dark slide themes, zero decorative stock backgrounds.
2. **13 Core Slides (`۰۱ / ۱۳` .. `۱۳ / ۱۳`):**
   - Expanded from 12 to 13 slides to give Financial Transparency (`S10` Cost Table + Allocation Bar), Investor Deal (`S11` Funding Ring + 25% Equity Offer + Unit Economics), and the 9-Block Business Model Canvas (`S12`) spacious, breathable layouts without cramming.
3. **Top-Left Large Full-Color Mirasa Mark-Only Logo (`mirasa-mark.svg`):**
   - Per user override (`2026-12-19`): **Mirasa mark is REMOVED from bottom-left `#deck-logos`**, and placed **large in original full colors** (`#202b32` / `#468bb9` / `#d98a36` / `#f2f4f5`, zero filters!) at the **top-left corner** of every slide:
     - `SLIDE-01` Cover: **`168×168 px`**
     - `SLIDE-02`..`SLIDE-12`: **`92×92 px`** (inside `.slide-head` opposite the right-aligned title)
     - `SLIDE-13` Closing + Team: **`112×112 px`**
   - **Bottom-left `#deck-logos`** retains **ONLY** the university emblems (`logo_eng_blue.png` + `logo_ut_blue.png`, `40px` height) as-is!
4. **Zero Presenter Names on Slides `01–12` or Footer:**
   - `#speaker-badge` is completely removed from the bottom-right footer (shows clean clickable `۰۱ / ۱۳` only).
   - Presenter names, roles, and student IDs appear **EXCLUSIVELY on `SLIDE-13` (last slide)**. Spoken handoffs live in `slides-config.js` `notes` (Presenter HUD, `H` key).
5. **AI Industrial Concept Labeling Rule:**
   - Any AI-generated visual (`concept_chatter_lathe.jpg`, `concept_mirasa_exploded.jpg`) must display its crisp hairline caption badge noting **«تصویرسازی مفهومی هوش مصنوعی (پیش از ساخت CAD / نمونه فیزیکی)»**. Never imply a concept render is a machined prototype.
6. **Optical Floor (65-Inch TV @ 7 m Target) & Active Refinement Backlog:**
   - Physical optics: `65"` `16:9` screen height `H = 809 mm` (`1 CSS px = 0.749 mm`), `7 m = 8.65H`.
   - **Target Optical Standard (Refinement Goal):** **Hard floor `>= 28–30 px`** for all jury-facing text, **`34–42 px`** for body bullets and core table cells, **`56–64 px`** for slide titles, and **`64–96 px`** for hero KPIs (WCAG AAA `>= 7:1` contrast, chart/diagram strokes `>= 2.5 px`, whitespace `>= 25%`).
   - *Active Refinement Targets:* Current dense elements on `S05` (`.sales-desc` `25px`), `S08` (`.as-item` `22px`), `S09` (`.gb-green` `16.5px`, bars `20–24px`), `S10` (`.cost-table` `23px`), `S11` (`.ph3-lev-note` `17px`, labels `20–25px`), `S12` (`.bmc-cell li` `21px`), and `S13` (`.pl-task` `23px`) are explicitly flagged in [`SLIDE_REFINEMENT_CHECKLIST.md`](./SLIDE_REFINEMENT_CHECKLIST.md) for interactive slide-by-slide decluttering and enlargement.
7. **BiDi & Numeral Integrity:**
   - Wrap multi-segment Latin acronyms (`CAD/FEA`, `B2B`, `B2C`, `FRF`, `FFT`, `SLA`, `FKM`) in `<span dir="ltr" class="en-term">`.
   - Prefer unambiguous **Persian comparison wording** (`طول به قطر ۶ یا بیشتر`, `حداقل ۱.۵`, `حداکثر قطر ۶۰ م.م`) or a **complete LTR math expression** (`<span dir="ltr" class="en-term">L/D ≥ 6</span>`) — never bare `≥` inside RTL prose or `<span dir="ltr">≤ ۶۰</span>` detached from a variable!
   - Use Persian **`تا`** (`۳۵ تا ۴۰٪`, `۱۴ تا ۲۸`, `۶۰ تا ۱۰۰`, `م۱ تا م۳`) instead of en-dashes (`–`) in ranges so RTL/LTR runs never invert endpoint order.
   - Write RTL progression arrows (`۹۲۵ ← ۴۸۵ م.ت`, `۳۰٪ ← ۶۱.۸٪`) directly in `dir="rtl"` (do **NOT** wrap arrow phrases in `dir="ltr"`!).
8. **Print-to-PDF Preview Standard (`@media print`):**
   - `@page { size: 13.333in 7.5in; margin: 0; }` (note: NO `landscape` keyword after explicit `<length> <length>` — CSS Paged Media rejects that combination!).
   - `#stage` scales `1920px` by `zoom: 0.66667`, `.slide:last-of-type { page-break-after: auto; }` eliminates trailing blank pages.
   - `S03` and `S04` keep stacked dual visual previews (`print-grid-2`, `print-stack-2`) so both the AI industrial concept render AND the Gap Map / FRF curve appear crisply on the preview PDF without splitting interactive HTML slides.
   - `window.MirasaVisuals.renderAllStaticForPrint()` synchronously draws all Canvas figures (`S01`, `S03`, `S04`, `S06`, `S08`, `S10`, `S11`) when `?all=1` loads or `beforeprint` fires.
9. **Interactive Animation & Motion Standard:**
   - Animate **only GPU-composited properties** (`transform`, `opacity`, `clip-path`) at 60 fps; avoid animating `width`/`height`/`top`/`left` during step transitions.
   - Use unified damped-physics easing **`cubic-bezier(0.22, 1, 0.36, 1)`** echoing Mirasa's mechanical vibration damping — smooth, purposeful, zero bouncy gimmicks.
   - Tie motion directly to narration and data (e.g., wave settling on Cover, Gantt RTL wipe, Cost Table row-to-slice spotlight sync, BMC 4-cluster progressive spotlight).
   - **Mandatory Print Parity:** All animations must resolve immediately to crisp, fully visible static frames under `?all=1` and `@media print`.
