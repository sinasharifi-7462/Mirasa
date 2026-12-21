# Mirasa (میراسا) — Interactive Slide-by-Slide Refinement Checklist

> **Purpose:** Persistent tracker for **multi-chat, human-in-the-loop refinement** of all 13 HTML slides (`Phase 2/Pitch_Deck_HTML/presentation/`) for effortless readability on a **65-inch TV at 7 meters**, radical simplicity, zero text clutter, creative interactive animations, and exact sync with [`../Deliverables/Financials/Financials.xlsx`](../Deliverables/Financials/Financials.xlsx).
>
> **Mandatory Companion Rulebook:** Read [`MENTOR_GUIDELINES.md`](./MENTOR_GUIDELINES.md) and [`02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md`](./02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md) before touching any slide.

**Current Deck:** `14` slides (`SLIDE-01`, `SLIDE-HOOK`, `SLIDE-02..13`; `1920×1080`, `Mirasa_Pitch_Deck_Ph2.pdf`, Spacebar-synced HUD teleprompter)  
**Financial SSOT (Synced `2026-12-20` / Audited `2026-12-21`):** `Financials.xlsx` → **`4,640.14 MT`** (`Ph1: 985.34 MT` + `Ph2: 3,654.81 MT`; Direct `3,866.98 MT` + `20%` reserve `773.16 MT`; Economic NRE `4,757.42 MT`; Row 5 real lab `281.49 MT`; Row 6 ads `180.00 MT`; Ph3 Pilot-10 `11,547.03 MT`; `25%` equity, `~2.33×` conditional MOIC).  
**HTML Display Sync Status:** Resolved — `SLIDE-09`, `SLIDE-10`, `SLIDE-11`, `SLIDE-12`, and `visuals.js` are live-synced to exact `Financials.xlsx` figures (`۴.۶۴ میلیارد`, `۹۸۵.۳ میلیون`, `۳.۶۵ میلیارد`, `۱۱.۵۵ میلیارد`).

---

## 1. Mandatory Interactive Refinement Protocol (Every New Chat)

When refining a slide (or `GLOBAL`), the AI agent **must** follow this exact 5-step loop:

1. **Inspect First (Zero Edits Yet):** Read the target slide in `index.html`, its CSS in `style.css`, its JS in `visuals.js` / `slides-config.js`, and inspect its live rendered PNG (`1920×1080`) + current font sizes.
2. **Critique & Propose Across 8 Axes:** Present a concise, opinionated critique and 2–3 concrete redesign/animation options covering:
   - **(1) 65" TV @ 7 m readability** (`1 CSS px = 0.749 mm`, `7 m = 8.65H` — hard floor `>= 28–30 px`, target `34+ px`)
   - **(2) Simplicity & cleanness** while preserving every required mentor/engineering datum
   - **(3) Zero text clutter** (strict word budget; move prose to HUD `notes`)
   - **(4) Creative, smooth interactive animation** (GPU `transform`/`opacity`/`clip-path`, `cubic-bezier(0.22, 1, 0.36, 1)`)
   - **(5) Visual hierarchy & 3-second glance test**
   - **(6) Contrast & glare resilience** (WCAG AAA `>= 7:1` on pure `#FFFFFF`)
   - **(7) Speaker-slide synergy, timing (`timeBudget`) & handoff cue**
   - **(8) Mentor guideline compliance, BiDi integrity, PDF parity & `Financials.xlsx` sync**
3. **Wait for Sina's Opinion:** Do **not** edit any file until Sina replies with his choices, tweaks, or pushback.
4. **Present Final Slide Plan & Confirm:** Summarize the exact final edits (copy, font sizes, layout, animation sequence, numeric updates) and wait for Sina's explicit go-ahead.
5. **Implement, Verify & Check Off:** Edit HTML/CSS/JS, run `node --check` + live headless Chrome CDP test (`1920×1080`, zero console errors, zero overflow, forward/back step check), re-export `Mirasa_Pitch_Deck_Ph2.pdf`, visually inspect PNGs, run the **12-Point Anti-Regression Gate** (`MENTOR_GUIDELINES.md §4`), update this checklist + commit log below, and push via `github-sync`.

---

## 2. Master Progress Dashboard

| ID | Slide Title & Owner (HUD Only) | Time | Words | Min CSS Font | 7 m TV Risk | Status | Refinement Commit |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`GLOBAL`** | Chrome, Logos, Motion Tokens, HUD & Print | — | — | `15px` (HUD notes) | Low | `[x] Done & Verified` | `8e0d7ca` |
| **`SLIDE-01`** | میله هوشمند میراسا — Sina (`CEO`) | `30s` | `37` | `32px` (`34px+` body) | Low | `[x] Done & Verified` | `8e0d7ca` |
| **`SLIDE-02`** | مسیر ارائه میراسا — Sina (`CEO`) | `45s` | `65` | `32px` (`34px` body) | Low | `[x] Done & Verified` | `bf95d74` |
| **`SLIDE-03`** | مسئله: چتر در تراشکاری طویل — Saghi (`CPO`) | `180s` | `91` | `28px` (`33–40px` body) | Low | `[x] Done & Verified` | `be39283` |
| **`SLIDE-04`** | راه‌حل: میراگر هوشمند میراسا — Amirali (`CTO`) | `180s` | `75` | `28px` (`30–40px` body) | Low | `[x] Done & Verified` | `7c2f1c4` |
| **`SLIDE-05`** | مشتری هدف، سه‌گانه خرید و روش فروش — Tahmineh (`CMO`) | `90s` | `92` | `29px` (`31–40px` body) | Low | `[x] Done & Verified` | `d4ff78e` |
| **`SLIDE-06`** | شواهد بازار و تمرکز جغرافیایی — Tahmineh (`CMO`) | `90s` | `60` | `28px` (`30–35px` body) | Low | `[x] Done & Verified` | `3dd9bbe` |
| **`SLIDE-07`** | مقایسه رقبا و مزیت رقابتی — Anahita (`CBDO`) | `90s` | `~99` *(+badges)* | `28px` (`31–36px` body) | Low | `[x] Done & Verified` | `3467e98` |
| **`SLIDE-08`** | مدل درآمد، بهای تمام‌شده و خدمات — Anahita (`CBDO`) | `90s` | `88` | `28px` (`30–34px` body) | Low | `[x] Done & Verified` | `59e7e6a` |
| **`SLIDE-09`** | نقشه راه و گانت چارت ۹ماهه — Mohammad (`COO`) | `55s` | `106` | `26px` (`28–31px` body) | Low | `[x] Done & Verified` | `72cf91d` |
| **`SLIDE-10`** | جدول هزینه‌ها و بودجه ۹ماهه — Mohammad (`COO`) | `65s` | `159` *(incl. nums)* | `28px` (`28–30px` table) | Low | `[x] Done & Verified` | `699a08f` |
| **`SLIDE-11`** | ساختار تأمین مالی و پیشنهاد سرمایه — Mohammad (`COO`) | `60s` | `124` *(incl. nums)* | `28px` (`28–56px` UI) | Low | `[x] Done & Verified` | `adf3c85` |
| **`SLIDE-12`** | بوم مدل کسب‌وکار میراسا — Sina (`CEO`) | `45s` | `173` *(all 1-line)* | `28px` (`28–29px` BMC) | Low | `[x] Done & Verified` | `909137b` |
| **`SLIDE-13`** | با سپاس از توجه شما + تیم — Sina (`CEO`) | `60s` | `86` *(incl. emails)* | `28px` (`28–72px` AAA) | Low | `[x] Done & Verified` | `1290825` |

*(Legend: `[ ] Pending` · `[~] In Discussion` · `[x] Done & Verified`)*

---

## 3. Pre-Audited Slide-by-Slide Refinement Cards

### `GLOBAL` — Shared Chrome, Typography, Motion & HUD
- **Current State:** Full-color `mirasa-mark.svg` top-left (`168px` cover, `92px` content, `112px` closing); UT/ENG logos bottom-left (`40px`, filtered `#footer-ink-blue`); counter `۰۱ / ۱۳` bottom-right; HUD uses `rgba(28, 38, 45, 0.95)` (slight background text bleed on white slides).
- **Critique Topics for Discussion:**
  - Confirm whether `mirasa-mark.svg` `92px` top-left feels balanced vs. slightly larger/cleaner margin, and verify bottom-left UT/ENG logo clarity/color (compare `#footer-ink-blue` vs. crisp native color).
  - Introduce unified CSS motion variables (`--ease-mirasa: cubic-bezier(0.22, 1, 0.36, 1)`, shared reveal durations, subtle slide cross-slide transition without dizzying pans).
  - Raise HUD background opacity to `0.985` or solid `#182228` so presenter notes stay razor-sharp during live talk.
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`
- **Applied (`G1-A`, `G2-B`, `G3-A`):** Opaque `#162027` (`rgba(22, 32, 39, 0.985)`) Presenter HUD with `15px` RTL notes (`line-height: 1.75`); kept bottom-left UT/ENG `#footer-ink-blue` slate filter untouched; unified `--ease-mirasa`, `--dur-slide`, `--dur-step` + `prefers-reduced-motion`; RTL directional horizontal slide glide (`.is-before` / `.is-after` → `.active`, no progress bar); darkened `#deck-status` counter ink (`0.72`); removed dead `#speaker-badge` CSS.

### `SLIDE-01` — میله هوشمند میراسا (Cover + Slogan | `37` words | `30s`)
- **Current Metrics:** Title `86px` (`#141c22`), slogan `44px` (`#854d0e` AAA), sub `34px`, footer meta `34px` (`#2c3b45`), UT text `34/32px`, `cover-wave-canvas`, `mirasa-mark.svg` `168px` (`filter: none`). **Low 7 m risk.**
- **Critique & Animation Ideas:**
  - Cleanest slide in the deck. Strengthened 3-tier hierarchy, deepened slogan & meta contrast to WCAG AAA (`>= 7:1`), fixed wave-to-ring port coupling, and added a 2.2s Damping Lock-In opening choreography with staggered GPU text entrance (full print/reduced-motion parity).
  - Kept horizon wave 100% iconic & word-free (`37` words). Added 1-second slogan pause cue in HUD notes.
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-02` — مسیر ارائه میراسا (4-Act Arc | `65` words | `45s`)
- **Current Metrics:** 4 horizontal columns with RTL progress spine & circular milestone nodes; `54/40/34/32px` typography, `1`-line titles, `2`-line balanced descriptions (zero orphan!), Act `۰۲` deepened to `#156599`, `<span dir="ltr" class="en-term">B2B</span>`, zero presenter names. **Low 7 m risk.**
- **Applied (`A1 + B1 + C1`):** Lands immediately on Step 1 (`data-step-initial="true"`, 3 clicks total); animated RTL gradient spine (`scaleX`) + locked nodes (`deltaPx: 0`) + active card spotlight (`translateY(-6px)` + tinted card border/fill, past acts `0.68`); rebalanced HUD pacing (`۰۰:۳۰ تا ۰۱:۰۵` acts + `۰۱:۰۵ تا ۰۱:۱۵` handoff); removed dead `.arc-who` & duplicate `.arc-tag`; full print/`?all=1`/reduced-motion parity.
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-03` — مسئله: چتر در تراشکاری طویل (`91` words | `6` beats | `180s`)
- **Current Metrics:** `.concept-badge` **`28px`** (`#2c3b45` AAA), Canvas labels **`30px`**, lower headers **`32px`**, Gap Map **`33–36px`**, bullets **`40px`** (all 1-line, active bold focus); print dual-stack `gap: 26px`, Gap Map **`26px`**. **Low 7 m risk.**
- **Applied (`A1 + B1 + C1` + 3D Coaxial Boring Cutaway):**
  - Rebuilt `#problem-chatter-canvas` into a crisp **3D horizontal coaxial internal-boring cutaway** matching `concept_chatter_lathe.jpg` (metallic turret collet chuck, Euler-Bernoulli bending boring bar, 45°-hatched hollow stepped shaft cutaway, deep concave bore shading, carbide insert biting upward with undulating chatter waviness & pulsing shockwave ripple, unclipped 3D elliptical spindle rotation arrow).
  - Consolidated `8 → 6` fluid beats (instant Step 1 entry via `data-step-initial="true"`, 5 clicks total); fixed `+۶` BiDi (`طول به قطر ۶ یا بیشتر`) & honest status (`مرحله فعلی: پیش از آزمون (۰ از ۱۲)`); `28px` Rule #3 badge; active-bullet focus + staggered Gap Map rows (`110ms`) + GPU layer scale/crossfade; zero-scroll concise HUD (`315/315`). Full print/reduced-motion parity.
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-04` — راه‌حل: میراگر هوشمند میراسا (`75` words | `6` steps | `180s`)
- **Current Metrics:** `.concept-badge` **`28px`** (`#2c3b45`), FRF ticks/legend **`30px`** AAA, controls **`32px`** (`.sim-model-note` darkened to `#43545f`), bullets **`40px`** (all 6 stay `1`-line, `h: 60`). **Low 7 m risk.**
- **Applied (`A1 + B1 + C1` + Realistic Damped Phase Lag):**
  - Rebuilt Layer 1 (`solution-cutaway-canvas`) in matching studio brushed-steel aesthetic with **transverse (`↕`)** bar oscillation + **realistic damped tungsten phase lag (`~115°` / `2.0 rad`, NOT rigid `180°`)**, vertical-compressing Viton/FKM O-rings, metallic golden/gunmetal knurled core, TiN carbide insert w/ Torx screw, and ambient studio shadow.
  - Added `1.1s` Step-6 **FRF peak-collapse sweep** (`6.06 → 1.32 μm/N`, `-78.2%`), live downward reduction arrow + badge (`افت ۷۸.۲٪` / `افت ۵۳.۱٪` tracking slider dynamically!), and clamped tuned-frequency pill (`۱۳۳.۸ هرتز`).
  - Instant Step 1 entry (`data-step-initial="true"`), active-bullet focus (`weight: 600`), tightened `28px` Rule #3 badge, and clean PDF Page 4 dual-stack alignment.
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-05` — مشتری هدف، سه‌گانه خرید و روش فروش (`92` words | `5` beats | `90s`)
- **Current Metrics:** Triad **`40/34/32px`** (AAA `#005a9c` / `#9a3e00` / `#15633b`), `B2B` (`62%`) **`34/31/29px`**, `B2C` (`38%`) **`32/30/29px`**, Action Bar **`32/35px`**, all single-row pills with zero wrapping/overflow, SVG connector aligned within `<= 0.3px`. **Low 7 m risk.**
- **Applied (`A1 + B1 + C1`):**
  - Replaced `25px` prose paragraphs with asymmetric **`62% / 38%` `B2B` vs. `B2C`** cards and crisp 1-row `29px` keyword pills (`دمو A/B`, `فاکتور رسمی و ۴۰٪ پیش‌پرداخت`, `سرویس دوره‌ای` vs. `کیت آب‌بند و یدکی`, `کارگاه تک‌مالک`).
  - Deduplicated bottom strip into a clean 2-column Strategic Action Bar (`اولویت ورود` + `مانع خرید و راهکار: تردید کارگاهی ← اثبات در محل`).
  - Instant Step 1 entry (`data-step-initial="true"`), `7 → 5` calm executive beats (`4` clicks in `90s`), GPU `clip-path` SVG Triad→`B2B` convergence connector + `70ms`-staggered pill rise + active-step spotlight; zero-scroll HUD (`289/289px`) with Tahmineh calm-cadence cue & bridge to `SLIDE-06`; full print/`?all=1`/reduced-motion parity.
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-06` — شواهد بازار و تمرکز جغرافیایی (`60` words | `5` beats | `90s`)
- **Current Metrics:** Bullets **`34–35px`** (all `1`-line, active bold focus), basis note **`28px`**, honesty banner **`32px`** (AAA `#9a3e00`), `#market-sizing-canvas` **`30px`** ticks/unit/legend/values/X-labels (AAA `#9a3e00` & `#005a9c`), `#iran-beachhead-canvas` **`28–30px`** cards/cities. **Low 7 m risk.**
- **Applied (`A2 + B1 + C1`):**
  - Reordered DOM cleanly (`Steps 1→4` bullets + `28px` Rentech/MIMT basis line → `Step 5` bottom `۰ از ۵۰` honesty banner, eliminating the old mid-list gap); trimmed **`89 → 60` words** (`min 24 → 28px`).
  - Built 2-layer visual swap: upgraded `TAM/SAM/SOM` bar chart (`30px` AAA, Steps `1–3`) ↔ **stylized Iran Beachhead Map** (`#iran-beachhead-canvas`, pulsing blue Tehran–Alborz radar, elbow leader to `فاز ۱ و ۲` card, animated dashed `فاز ۳ به بعد` arcs to `اراک`, `اصفهان`, `اهواز`, Steps `4–5`).
  - Instant Step 1 entry (`data-step-initial="true"`), active-bullet spotlight, zero-scroll HUD (`289/289px`) w/ Anahita handoff, and full `print-stack-2` PDF Page 6 parity (`946×365px` full-width dual stacked canvases, `align-items: stretch`).
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-07` — مقایسه رقبا و مزیت رقابتی (`~99` prose words + status badges | `5` beats | `90s`)
- **Current Metrics:** `.m-brand` English global brands **`28px`** AAA `#2c3b45` (up from `21px`, zero clipping: `309/444px`, `251/395px`, `179/328px`), body cells **`31px`**, headers **`32–36px`**, `.is-alert` **`#9a3e00`** AAA. **Low 7 m risk.**
- **Applied (`A1 + B1 + C1`):**
  - Rebalanced 5-column booktabs grid (`152px 1.15fr 1.18fr 1.05fr 0.87fr`), lifted all 6 named competitors (`Sandvik · Seco · ISCAR`, `Kennametal · MAQ`, `PZT Systems`) to **`28px` AAA**, and added crisp semantic status circles (`✓` `#15633b` / `~` `#2c3b45` / `✗` `#9a3e00` / `!` `#9a3e00`).
  - Fixed `تأمین` / `تأخیر`, deduplicated repeated `تحریم`/`بسیار بالا`, eliminated the Row-4 Col-5 orphan (`قطعات تحریمی`), keeping Rows `2–5` uniform sleek single lines.
  - Instant Step 1 entry (Header + Row 1), RTL row glide + active-row spotlight + Step-5 Mirasa column lock-in frame (`is-mirasa-locked`), zero-scroll HUD (`289/289px`) w/ bridge to `SLIDE-08`, and clean PDF Page 7 (`13` pp, `960×540 pts`).
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-08` — مدل درآمد، بهای تمام‌شده و خدمات (`88` words | `5` beats | `90s`)
- **Current Metrics:** Bullets **`34px`** (all `1`-line, active bold focus), `.as-head` **`30px`**, `.as-item` **`28px`** (`2×2` tiles, all `1`-line, up from `22px`!), COGS chart ticks/unit/legend/pill/X-labels **`30px`** (`34px` totals `۹۲۵` / `۴۸۵`), `.s08-margin-bar` **`31px`** (1-line, zero overflow). **Low 7 m risk.**
- **Applied (`A1 + B1 + C1`):**
  - Rebalanced right column (`34px` bullets freeing `95px`) and upgraded After-Sales box (`#15633b` AAA) into 4 crisp **`28px`** staggered tiles preserving every Rule #7 term (`۱۲ ماه گارانتی`, `سرویس ۶ماهه`, `پاسخ ۲۴ · اعزام ۷۲ ساعت`, `آموزش و کیت یدکی`, `تهران و البرز`).
  - Upgraded `#cogs-localization-canvas` to **`30px` AAA** (`#15633B`, `#C45300`, widened `166px` `−۴۷.۵٪` pill); clarified net margin bar (**`حاشیه سود خالص (پس از ۳٪ گارانتی): ۳۰٪ ← ۶۱.۸٪`**) eliminating jury mental-math confusion.
  - Instant Step 1 entry (`6 → 5` balanced beats), active-bullet focus, live `0.85s` **`۳۰.۰٪ → ۶۱.۸٪`** count-up on Step 5, zero-scroll HUD (`315/315px`) w/ Mohammad handoff, and clean PDF Page 8 (`13` pp, `960×540 pts`).
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-09` — نقشه راه و گانت چارت ۹ماهه (`106` words | `5` beats | `55s`)
- **Current Metrics:** Gate pills / `gb-green` **`26px`** (up from `16.5px`/`20px`!), labels / months / bars / Ph3 callout **`28px`**, guardrails **`30/31px`** (both strictly `1`-line, `67px` clear above footer). **Zero `م.ت`!** **Low 7 m risk.**
- **Applied (`A1 + B1 + C1` + No-`م.ت` Rule):**
  - Synced Phase 3 **`۱۱.۴ → ۱۱.۵۵ میلیارد`** (`Financials.xlsx`: `11,547.03 MT`); verified Ph1 `۰.۹۹ میلیارد`, Ph2 `۳.۶۵ میلیارد`, Ads `۱۸۰ میلیون تومان`, Cash trough `منفی ۱.۰۱ میلیارد`. Persisted Sina's **no-`م.ت` rule** in `USER_INSTRUCTIONS_AND_PREFERENCES.md` & `MENTOR_GUIDELINES.md`.
  - Removed duplicate month strings inside bars, placed external **`۱۱.۵۵ میلیارد ←`** pill beside `م۱۰+` green bar, fixed `z-index` so bars sit cleanly **in front** of dashed gate lines, deepened all bar fills to WCAG AAA (`#005a9c` / `#0f5a8c` / `#9a3e00` / `#43545f` / `#15633b`), fixed `تأمین`, and centered gate pills squarely over dividers.
  - Instant Step 1 entry (`data-step-initial="true"`), GPU RTL `clip-path` bar sweep + staggered `.gantt-ext-callout` glide, zero-scroll HUD (`315/315px`) w/ `SLIDE-10` bridge, and clean PDF Page 9 (`13` pp, `960×540 pts`).
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-10` — جدول هزینه‌ها و بودجه ۹ماهه (`159` tokens incl. numbers/dots | `6` beats | `65s`)
- **Current Metrics:** `.fin-hero-num` **`50px`**, `.fin-hero-sub` / `.ftp-pill` / `#budget-alloc-canvas` `%` / `thead` / `tbody` **`28px`**, `tfoot` **`30px`**, all rows strictly 1-line (`h: 53–62px`), **`87px` clear above footer**. **Zero `م.ت`, zero row numbers, zero UT-lab-access wording!** **Low 7 m risk.**
- **Applied (`A1 + B1 + C1` + Polish `699a08f`):**
  - Synced exact `Financials.xlsx` figures using **billion scaling for `>= 1,000` MT** (**`۴.۶۴ میلیارد تومان`**, `Ph1: ۹۸۵.۳ میلیون`, `Ph2: ۳.۶۵ میلیارد`, Materials `۳.۰۱ میلیارد`, Direct **`۳.۸۷ میلیارد`**, Reserve **`۷۷۳.۲ میلیون`**, `۱۵,۴۸۳` دلار; subgroup shares `83.3% + 16.7% = 100.0%`); eliminated all `م.ت`, redundant row numbers (`۱.`–`۷.`, `(۱ تا ۶)`), and UT-lab-access mentions (neutral commercial-rate framing `۴۹ ساعت آزمون مودال و شیکر (تعرفه آزاد) + کارگاه`).
  - Compact **4-col `28–30px` booktabs table** (`27% / 47% / 17% / 9%`, `sw === cw` zero wrap), WCAG AAA slice/pill fills, `border-collapse: separate` live (zero ghost borders) + `collapse` in `@media print`.
  - Instant Step 1 entry (`data-step-initial="true"`, `0.7s` `0.00 → 4.64` count-up + RTL bar sweep), **`6` beats** (`Steps 2/3/4/5` spotlight Row 2 blue / Lab green / Ads gold / **`۱۶.۷٪` Reserve orange** w/ `#fdf3ec` tint + `focusRect` border; `Step 6` unlocks all 7 slices w/ Grand Total), interactive **row-hover → bar spotlight**, zero-scroll HUD (`315/315px`) w/ `SLIDE-11` bridge, and clean PDF Page 10 (`13` pp, `960×540 pts`).
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-11` — ساختار تأمین مالی و پیشنهاد سرمایه‌گذاری (`124` tokens incl. numbers | `4` beats | `60s`)
- **Current Metrics:** `#funding-donut-canvas` center **`56px / 28px`**, Deal Card **`46px / 30px / 28px`**, Phase 3 box / Funding Table **`28–29px`**, Unit Economics **`32px / 28px`**, **`73px` clear above footer**. **Zero `م.ت`!** **Low 7 m risk.**
- **Applied (`A1 + B1 + C1`):**
  - Synced exact `Financials.xlsx` figures using **billion scaling** (`۹۸.۷ میلیون` `2.1%`, `۹۸۵.۳ میلیون` `20.8%`, `۳.۶۵ میلیارد` `77.1%` → **`۴.۷۴ میلیارد`**; Ph3 **`۱۱.۵۵ میلیارد`** = `۵.۵۲` advance `48%` + `۶.۰۳` facility `52%`; `۲۵٪` equity / `۱۳.۹۲ میلیارد` pre-money / `~۲.۳×` conditional MOIC: `۲.۷۱ + ۸.۱۱`). Removed all `م.ت` and fixed `تأمین` typo, `۲.۳×` BiDi wrap (`.s11-moic-wrap`), and `.ue-val.is-green` (`#15633b` AAA).
  - Removed redundant `21px` Donut legend (replaced with color-matched dots in Funding Table + hover → arc spotlight); deepened Phase 3 bar fills to AAA `#15633b` / `#005a9c`; trimmed words **`169 → 124`** (`min 17 → 28px`), vertically centered composition (`73px` clear above footer).
  - Instant Step 1 entry (`data-step-initial="true"`, radial Donut sweep + `۰.۰۰ → ۴.۷۴` count-up + Funding Table w/ hover sync), `4` beats (`Step 2` Ph3 RTL `clip-path` wipe → `Step 3` Deal `0.75s` `۲۵٪` & `۲.۳×` count-ups → `Step 4` staggered Unit Econ reveal), zero-scroll HUD (`289/289px`) w/ Sina handoff, and pixel-identical PDF Page 11 (`13` pp, `960×540 pts`).
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-12` — بوم مدل کسب‌وکار میراسا (`173` tokens, **all 31 bullets 1-line** | `5` beats | `45s`)
- **Current Metrics:** `.bmc-head` **`29px`**, `.bmc-cell li` **`28px`**, **all 9 cells `overflowY: false` (`sh === ch`)**, true **`50% / 50%`** Osterwalder bottom split (`870px` each), **`54px` clear above footer**. **Zero `م.ت`, zero `تامین` typos!** **Low 7 m risk.**
- **Applied (`A1 + B1 + C1`):**
  - Distilled **`224 → 173` tokens** across all 9 Osterwalder blocks (`21 → 28px` bullets, `25 → 29px` headers) — **every single bullet renders strictly on 1 crisp line** with zero orphan wraps. Removed both `م.ت` occurrences (`۲۸۱.۵ میلیون آزمون + ۱۸۰ میلیون تبلیغات`), fixed both `تأمین` typos, deepened fills/inks to WCAG AAA (`#00508c` / `#15633b` / `#854d0e` / `#141c22`), and upgraded to a 10-track grid for a balanced **`50% / 50%`** bottom row.
  - Instant Step 1 entry (`data-step-initial="true"`), **cinematic 5-beat FLIP Hero-to-Grid choreography** (`909137b`): empty white stage at start → active cluster presented **BIG on center stage** (`1.20×–1.48×`) w/ damped-wave progress ribbon + bespoke engineering vector line art (header badges on compact cards, oversized watermarks on tall/bottom cards) → **shrinks smoothly into exact Osterwalder grid slots** and **softly blurs (`blur(4px)`) into the background** as the next cluster blooms → Step 5 unlocks all 9 blocks crisp & unblurred at `100%`; full static parity in PDF Page 12 (`13` pp, `960×540 pts`), zero-scroll HUD (`289/289px`).
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

### `SLIDE-13` — با سپاس از توجه شما + تیم بنیان‌گذار (`86` tokens incl. emails | `5` beats | `60s`)
- **Current Metrics:** Title **`72px`**, slogan **`38px`** (`#854d0e`), sub **`32px`**, pillar head **`34px`**, founder name **`30px`**, pillar-matched role **`29px`**, task & UT email **`28px`** (`#2c3b45` AAA, zero wrap/overflow; widest email `navidi.amirali@ut.ac.ir` = `312/522px`), centered `mirasa-mark.svg` (`92×92`, `filter: none`, flat `10px` white gap) inside minimalist `960×108` damped-wave-to-calm centerpiece matching `SLIDE-01`, **`113px` clear above footer**. **Low 7 m risk.**
- **Applied (`A1 + B1 + C1` + Medallion v2 `1746f80` + Swiss-Minimalist v3 `1290825`):**
  - Replaced student IDs & removed standalone bottom CEO email pill with **all 6 canonical UT emails** (`sharifi.s@ut.ac.ir`, `besharat.m@ut.ac.ir`, `navidi.amirali@ut.ac.ir`, `asadi.s@ut.ac.ir`, `abouei.t@ut.ac.ir`, `kakavand.a@ut.ac.ir`) cleanly stacked beneath each member's task line; fixed **`تامین → تأمین`**, kept **`ابویی`** intact, squared top pillar borders (`0 0 10px 10px`).
  - Repositioned `mirasa-mark.svg` from top-left to dead-center inside a **Swiss-minimalist damped-wave-to-calm bookend** (`#s13-damper-canvas`, `960×108`, matching `SLIDE-01`): zero ticks/needles/halo/shadows — one clean `3.4px` `#468BB9` cosine-tapered sine wave entering the left port → flat `92×92` full-color mark w/ `10px` white breathing gap → one clean `3.4px` `#005A9C` stroke quenching smoothly (`1.5s`) into a razor-flat calm line exiting the right port.
  - **5-beat Vertical Hero-to-Team choreography:** `Step 1` starts the thank-you block mathematically dead-center vertically (`heroCenterY: 520px`, `scale(1.08)`, team hidden) → `Step 2` glides the hero smoothly upward (`0.78s`) and spotlights Pillar 1 → `Steps 3–4` spotlight Pillars `2–3` (dimming past pillars to `0.78`) → `Step 5` balances all 3 at `100%`; reverse `5→1` glides back to center; zero-scroll HUD (`210/210px`), pixel-identical PDF Page 13 (`13` pp, `960×540 pts`).
- **Progress:** `[x] Critiqued & Discussed` · `[x] Plan Approved` · `[x] Implemented & Verified` · `[x] Pushed`

---

## 4. Session Refinement Changelog

| Date | Slide(s) Refined | Key Changes | Commit |
| :--- | :--- | :--- | :---: |
| `2026-12-20` | *Checklist Created* | Baseline audit completed (`56c5107`); `Financials.xlsx` & docs synced to `4,640.14 MT` | `6f4b6d2` |
| `2026-12-20` | `GLOBAL` + `SLIDE-01` | `G1-A` opaque HUD (`15px` notes), `G2-B` slate footer logos kept, `G3-A` motion tokens + RTL glide (no bar) + counter `0.72` + dead CSS cleanup; `S1-A` `86/44/34/34px` AAA cover hierarchy (`#854d0e` slogan), `S2-A` Damping Lock-In 2.2s wave intro + port coupling + staggered rise, `S3-A` pure iconic wave, 1s pause HUD cue, PDF re-exported (`13` pp, `960×540 pts`) | `8e0d7ca` |
| `2026-12-20` | `SLIDE-02` | `A1` balanced 2-line hooks (`75 → 65` words incl. tags, `54/40/34/32px`, `#156599` Act `۰۲`, `.en-term` `B2B`, color-matched tags), `B1` instant Step 1 entry (3 clicks), `C1` animated RTL progress spine + locked nodes (`deltaPx: 0`) + active card spotlight (`-6px`), dead `.arc-who`/duplicate `.arc-tag` cleanup, HUD rebalanced, PDF re-exported (`13` pp, `960×540 pts`); gradient lock fix `23ab9c8` | `bf95d74` |
| `2026-12-20` | `SLIDE-03` | `A1+B1+C1` 3D horizontal coaxial internal-boring cutaway (matching AI photo) + pulsing shockwave ripple + unclipped 3D rotation arrow, `8 → 6` beats (instant Step 1), `28px` Rule #3 badge, `30px` canvas labels, `33px` AAA Gap Map stagger, active-bullet focus, BiDi/copy polish (1-line `۰ از ۱۲`), zero-scroll HUD, print dual-stack `gap: 26px` / `26px` Gap Map | `be39283` |
| `2026-12-20` | `SLIDE-03` (3D v2) | Upgraded to studio-grade left-front half-section 3D cutaway (consistent rightward back rims, zero protruding ears, chamfered dark-steel turret + split-clamp collet, 7-stop per-slice bending bar, 48% bore fill, TiN carbide insert w/ Torx screw, 3D chatter ribs, ambient shadows, rounded comparison cards); corrected label `ارتعاش شعاعی → ارتعاش خمشی` | `55a524f` |
| `2026-12-20` | `SLIDE-04` | `A1+B1+C1` studio brushed-steel cutaway w/ transverse (`↕`) damped tungsten phase lag (`~115°`, NOT rigid `180°`) + radial O-rings + TiN insert; `1.1s` FRF peak-collapse sweep + live `افت ۷۸.۲٪` drop arrow & `۱۳۳.۸ هرتز` pill + `30px` ticks/legend; instant Step 1, 1-line active-bullet focus, `#43545f` `.sim-model-note`, `28px` Rule #3 badge, clean PDF Page 4 | `7c2f1c4` |
| `2026-12-20` | `SLIDE-05` | `A1+B1+C1` asymmetric `62%/38%` `B2B`/`B2C` split w/ single-row `29px` keyword pills (`121 → 92` words, min `25 → 29px`), deduplicated 2-col Action Bar (`32/35px`), AAA `#9a3e00`/`#15633b` inks, SVG Triad→`B2B` convergence connector (`<= 0.3px` exact) + `clip-path` wipe + `70ms` pill stagger, instant Step 1 (`7 → 5` calm beats), zero-scroll HUD (`289/289px`), PDF re-exported (`13` pp, `960×540 pts`) | `d4ff78e` |
| `2026-12-20` | `SLIDE-06` | `A2+B1+C1` 2-layer swap (`30px` AAA `TAM/SAM/SOM` chart ↔ stylized Iran Beachhead Map w/ pulsing Tehran–Alborz radar, leader cards & animated dashed `اراک`/`اصفهان`/`اهواز` arcs), `89 → 60` words (`min 24 → 28px`, 1-line `34–35px` bullets + `28px` basis note + `32px` bottom `۰ از ۵۰` honesty card), instant Step 1, zero-scroll HUD (`289/289px`), full-width `946×365` `print-stack-2` PDF Page 6 (`13` pp, `960×540 pts`) | `3dd9bbe` |
| `2026-12-20` | `SLIDE-07` | `A1+B1+C1` rebalanced 5-col booktabs matrix (`21 → 28px` AAA global brands, `31–36px` cells), semantic `✓/~/✗/!` status circles (`#15633b`/`#9a3e00`), `تأمین`/`تأخیر` + `قطعات تحریمی` orphan fix (Rows `2–5` uniform 1-line), instant Step 1, RTL row glide + spotlight + Step-5 Mirasa column lock-in, zero-scroll HUD (`289/289px`) w/ `S08` bridge, PDF Page 7 (`13` pp, `960×540 pts`) | `3467e98` |
| `2026-12-20` | `SLIDE-08` | `A1+B1+C1` rebalanced `34px` bullets + **`28px`** staggered 2×2 After-Sales card (up from `22px`, all 1-line, `#15633b` AAA), `30px` AAA COGS chart (`166px` `−۴۷.۵٪` pill, `34px` totals `۹۲۵`/`۴۸۵`), `پس از ۳٪ گارانتی` net-margin bar (`31px`, 1-line) + live `0.85s` count-up (`۳۰٪ → ۶۱.۸٪`), instant Step 1 (`6 → 5` beats), zero-scroll HUD (`315/315px`), PDF Page 8 (`13` pp, `960×540 pts`) | `59e7e6a` |
| `2026-12-20` | `SLIDE-09` | `A1+B1+C1` + **no-`م.ت` rule** persisted (`USER_INSTRUCTIONS_AND_PREFERENCES.md` + `MENTOR_GUIDELINES.md`); `۱۱.۴ → ۱۱.۵۵ میلیارد` synced; **`16.5 → 26–28px`** bars/labels/months + external **`۱۱.۵۵ میلیارد ←`** pill; z-index fix (bars over gate lines), AAA fills, `1`-line `30/31px` guardrails, instant Step 1, RTL `clip-path` wipe, zero-scroll HUD (`315/315px`), PDF Page 9 (`13` pp, `960×540 pts`) | `72cf91d` |
| `2026-12-20` | `SLIDE-10` | `A1+B1+C1` exact `Financials.xlsx` sync (`4,640.1` = `985.3`/`3,654.8`; Direct `3,867.0` + Reserve `773.1`), **zero `م.ت`**, compact 4-col **`28–30px`** AAA booktabs table (`50px` hero, `28px` pills & canvas `%`, `87px` clear above footer, 1-line all rows), live `border-collapse: separate` (no ghost borders), instant Step 1 + `0.7s` count-up + 5-beat bidirectional **Row ↔ Bar spotlight** + Q&A hover, zero-scroll HUD (`236/236px`) w/ `S11` bridge, PDF Page 10 (`13` pp, `960×540 pts`) | `abe8a0d` |
| `2026-12-20` | `SLIDE-10` (polish) | Added **billion-scaling rule** (`>= 1,000 MT → میلیارد`: `۴.۶۴ میلیارد`, `۳.۶۵ میلیارد`, `۳.۰۱ میلیارد`, `۳.۸۷ میلیارد`, `۷۷۳.۲ میلیون`) & **neutral commercial-lab rule** (`USER_INSTRUCTIONS_AND_PREFERENCES.md` + `MENTOR_GUIDELINES.md`); removed row numbers (`۱.`–`۷.`, `(۱ تا ۶)`) & UT-lab-access wording; added **Step 5 `۱۶.۷٪` orange Reserve spotlight** (`6` beats total), zero-scroll HUD (`315/315px`), PDF Page 10 (`13` pp, `960×540 pts`) | `699a08f` |
| `2026-12-20` | `SLIDE-11` | `A1+B1+C1` exact `Financials.xlsx` sync w/ billion scaling (`۴.۷۴ میلیارد` = `۹۸.۷ میلیون` + `۹۸۵.۳ میلیون` + `۳.۶۵ میلیارد`; Ph3 `۱۱.۵۵ میلیارد` = `۵.۵۲`+`۶.۰۳`; `۲۵٪`/`۱۳.۹۲ B`/`~۲.۳×`), **zero `م.ت`**, **`17 → 28–56px` AAA**, `169 → 124` tokens, removed duplicate donut legend + added **table-row → donut arc hover**, fixed `تأمین`, `.s11-moic-wrap` (`۲.۳×`), and `.ue-val.is-green` (`#15633b`), instant Step 1 + 4 beats (Ph3 RTL wipe, `0.75s` Deal count-ups, staggered UE strip), `73px` clear above footer, zero-scroll HUD (`289/289px`), PDF Page 11 (`13` pp, `960×540 pts`) | `adf3c85` |
| `2026-12-20` | `SLIDE-12` | `A1+B1+C1` 10-track **`50/50`** Osterwalder BMC, **`21 → 28px` bullets / `25 → 29px` headers** (all **31 bullets 1-line**, all 9 cells `overflowY: false`), `224 → 173` tokens, **zero `م.ت`**, fixed `تأمین` ×2, WCAG AAA fills, instant Step 1 + **5-beat 4-cluster spotlight + Q&A hover**, `54px` clear above footer, zero-scroll HUD (`289/289px`), PDF Page 12 (`13` pp, `960×540 pts`) | `fd890c6` |
| `2026-12-20` | `SLIDE-12` (FLIP v2) | Upgraded to **cinematic FLIP Hero-to-Grid BMC animation**: empty white background at start → active cluster presented **BIG** (`1.20×–1.48×`) w/ damped-wave ribbon + bespoke SVG engineering art (zero text overlap) → **shrinks smoothly into exact Osterwalder slot & blurs (`blur(4px)`)** as next cluster blooms → Step 5 unlocks all 9 unblurred at `100%`; PDF Page 12 static parity verified (`13` pp, `960×540 pts`) | `909137b` |
| `2026-12-20` | `SLIDE-13` | `A1+B1+C1` **`13/13 COMPLETE!`** Lifted **`23 → 28–74px` AAA** (all 6 founders' names, pillar-matched roles, 1-line tasks & IDs), fixed **`تامین → تأمین`**, kept `sharifi.s@ut.ac.ir` in crisp `34px` pill & `ابویی` intact, squared top pillar borders, **Damped-Wave-to-Calm horizon SVG** w/ breathing ring, instant Step 1 + **4-beat pillar spotlight intro**, `110px` clear above footer, zero-scroll HUD (`236/236px`), PDF Page 13 (`13` pp, `960×540 pts`) | `6a235db` |
| `2026-12-20` | `SLIDE-13` (Medallion v2) | Repositioned `mirasa-mark.svg` to dead-center inside live **`1120×154` Living Mirasa Damper Medallion** (damped blue harmonic wave → 24-tick vernier collar w/ oscillating `#D98A36` needles & halo → steady green line w/ gliding calm beads); **5-beat vertical hero push-up** (`Step 1` dead-center at `y=520px` → glides up revealing Pillars `1–3` → settles); replaced SIDs w/ **all 6 UT emails** (`28px` AAA, zero wrap) & removed standalone bottom CEO email pill; updated `USER_INSTRUCTIONS_AND_PREFERENCES.md` + `MENTOR_GUIDELINES.md`; PDF Page 13 (`13` pp, `960×540 pts`) | `1746f80` |
| `2026-12-20` | `SLIDE-13` (Minimalist v3) | Simplified centered centerpiece (`960×108`) to match `SLIDE-01` Swiss-minimalist aesthetic: stripped vernier ticks, needles, halos, echo wave, beads, end-caps & shadows; one clean `3.4px` `#468BB9` sine wave → flat `92×92` `mirasa-mark.svg` w/ `10px` white gap → one `3.4px` `#005A9C` `1.5s` quench-to-flat calm line; `113px` clear above footer, PDF Page 13 (`13` pp, `960×540 pts`) | `1290825` |

---

## 5. Copy-Paste Kick-Start / Continue Prompt for New Chats

```text
We are interactively refining the Mirasa 13-slide HTML Pitch Deck (`Phase 2/Pitch_Deck_HTML/presentation/`) slide by slide.

Before doing anything, read these files carefully:
1. `USER_INSTRUCTIONS_AND_PREFERENCES.md`
2. `Phase 2/Pitch_Deck_HTML/MENTOR_GUIDELINES.md` (mandatory non-regression rules — do NOT violate any rule!)
3. `Phase 2/Pitch_Deck_HTML/SLIDE_REFINEMENT_CHECKLIST.md` (track progress and check which slide is next)
4. `Phase 2/Pitch_Deck_HTML/02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md`

Target for this session: [PICK ONE: "the next pending slide in the checklist" OR e.g. "SLIDE-09"]

Follow this exact interactive workflow — DO NOT edit any files until I approve the final plan:
1. Inspect the target slide's HTML, CSS, JS, live rendered state at 1920x1080, computed font sizes, and PDF preview.
2. Critique the slide honestly and propose concrete redesign & improvement options across:
   - Readability on a 65-inch TV from 7 meters (`1 CSS px = 0.749 mm`, target >= 34px body / hard floor >= 28–30px)
   - Simplicity and cleanness while preserving every required datum
   - Eliminating text clutter (tight word budget; push prose into HUD notes)
   - Smooth, professional, creative interactive animations (GPU transform/opacity/clip-path, damped physics easing, full print parity)
   - Visual hierarchy, contrast under classroom glare, speaker timing/handoff synergy, BiDi/RTL accuracy, and exact sync with `Financials.xlsx` (`4,640.14 MT` baseline).
3. Stop and ask for my opinion on your critique and options.
4. Once I reply, present the updated FINAL slide plan and wait for my confirmation.
5. After I confirm, implement the edits, verify live in headless Chrome (1920x1080, zero console errors, zero overflow, step animations + HUD + print parity), re-export `Mirasa_Pitch_Deck_Ph2.pdf`, inspect the rendered PNG, run the 12-point anti-regression gate in `MENTOR_GUIDELINES.md`, update `SLIDE_REFINEMENT_CHECKLIST.md`, and push via `github-sync`.
```
