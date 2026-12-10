# Mirasa (میراسا) — Master Pitch Deck Framework, 6-Member Timeline & Spoken Presentation Guide

**Baseline Date:** `۱۴۰۵/۰۹/۱۲` (`2026-12-03`) | **OpEx & Defense Review:** `۱۴۰۵/۰۹/۱۷` (`2026-12-08`) | **FX Anchor:** `299,700 Toman/USD`  
**Frozen Engineering Spec:** `Set B` (`D = 80.0 mm`, `L_total = 960.0 mm`, `Overhang = 640.0 mm` / `L/D = 8`, `Shank = 320.0 mm` / `4D`)  
**Total Presentation Duration:** **`18:00` (`1,080 s`)** — **`3:00` (`180 s`) per team member** (`12` Core Slides + `8` Backup Slides `B1–B8`)  
**Narrative Balance (`Meetings/Meeting_01_Summary.md`):** **`40%` Engineering & Physics (`CPO + CTO`)** / **`60%` Customer, Market, Competition, Business Model, Finance & Leadership (`CMO + CBDO + COO + CEO`)**

> **Single Source of Truth Alignment:** Every engineering parameter, market band, COGS figure, OpEx figure, and capital tranche in this document is locked to [`Phase 2/Pitch_Deck_Prep/PITCH_DECK_SLIDE_BY_SLIDE_SPEC.md`](../Pitch_Deck_Prep/PITCH_DECK_SLIDE_BY_SLIDE_SPEC.md), [`Phase 2/Deliverables/Financials/Financials.xlsx`](../Deliverables/Financials/Financials.xlsx), [`Phase 2/Simulations/savd_model.py`](../Simulations/savd_model.py), [`Phase 3/Presentation_Plan/README.md`](../../Phase%203/Presentation_Plan/README.md), and [`STARTUP_STATUS_AND_ROADMAP_REPORT.md`](../../STARTUP_STATUS_AND_ROADMAP_REPORT.md).

---

## 1. Deck Architecture & Locked Team Decisions

### 1.1 Structure Overview (`20 Slides Total`)
- **Core Deck (`Slides 01–12`, presented live in `18:00`):**
  - `Slide 01` — Cover (`عنوان`)
  - `Slide 02` — Agenda & Member Roles (`فهرست ارائه و نقش اعضا`)
  - `Slide 03` — Section 1/9: Problem (`مسئله: چتر در تراشکاری طویل`)
  - `Slide 04` — Section 2/9: Solution (`راه‌حل: SAVD با راهنمای FFT`)
  - `Slide 05` — Section 3/9: Customer (`مشتری هدف و سه‌گانه خرید`)
  - `Slide 06` — Section 4/9: Market Evidence (`شواهد و اندازه بازار ایران`)
  - `Slide 07` — Section 5/9: Competitors & Advantage (`مقایسه رقبا و مزیت رقابتی`)
  - `Slide 08` — Section 6/9: Initial Revenue Model (`مدل اولیه درآمد و COGS`)
  - `Slide 09` — Section 7/9: Capital Need & Use of Funds (`نیاز سرمایه و محل مصرف`)
  - `Slide 10` — Section 8/9: Roadmap & Control Gates (`نقشه راه و گیت‌های کنترلی`)
  - `Slide 11` — Section 9/9: Team Summary (`تیم بنیان‌گذار و مسئولیت پاسخ‌گویی`)
  - `Slide 12` — Closing (`تشکر و قدردانی`)
- **Backup Deck (`Slides B1–B8`, Q&A defense only — accessed on demand via `B` drawer):**
  - `B1` (`CTO`) — Frozen Set B Geometric & Modal Specs
  - `B2` (`COO`) — BOM, 100% Import Burden & Localization Cost-Down
  - `B3` (`COO`) — 3-Level Break-Even & Y1 Monthly Cash Flow
  - `B4` (`CBDO`) — Patent Freedom-to-Operate (`FTO`) & `OFAC` Dual-Use Risk
  - `B5` (`CPO`) — Radical Transparency: Simulation vs. Pending Lab Tests (`TEST-001..012`) & Interviews (`INT-001..050`)
  - `B6` (`CTO`) — 2-DOF `FRF`, `Sims 2007` Optimization, `SLD` (`N_lobes = 80`) & `RK4` Time Suppression
  - `B7` (`CEO`) — Financial Gate Comparison (`Ph1+2` vs. `Ph3`) & Explicit `FKM` Mold Exclusion
  - `B8` (`CTO`) — Rear-Flange Sensor, Comb-Filtered `FFT` & `M16×1.5` Preload Calibration

### 1.2 Locked Numerical Invariants (Must Never Drift Across Slides or Speech)

| Parameter | Locked Value | Context / Disclosure Rule |
| :--- | :--- | :--- |
| **Frozen Hardware (`Set B`)** | `D = 80.0 mm`, `L = 960.0 mm` (`640 mm` overhang / `L/D = 8` + `320 mm` shank), `m_d = 2.986 kg` (`W-Ni-Fe`), `121.35 mL PDMS (10,000 cSt)`, `0.75 mm` radial gap (`PTFE MECH-008`), `SF >= 1.5` | Analytical design baseline; `TEST-001..012` = `0/12` executed |
| **Tuning & Dynamic Targets** | `130–210 Hz` via `M16×1.5` (`0–6 mm` / `4` turns, `k: 1.99–5.20 MN/m`); `-78.2%` FRF peak (`6.06 -> 1.32 um/N`); `4.80×` stable depth (`0.450` vs `0.094 mm`); `-97.7%` RMS in `0.084 s` (`Ra = 1.03 um`) | Always state aloud as **analytical simulation targets (`savd_model.py`, `Sims 2007`)**, not workshop measurements yet |
| **Unit Economics (`Batch-10`)** | 100% Import `COGS = 924.84 MT` (`$3,085.89`); Localized `COGS = 485.28 MT` (`-47.5%`, Near-Net `WHA` + Potted `ADXL1002`); `Direct-B2B = 1,380.36 MT`; `Channel List = 1,700.08 MT` | Pending written vendor proformas (`Written_Supplier_Quotes/`) |
| **Market Sizing (Iran, `Rentech`)** | `TAM = 110.4–476.0 B Toman` (`80–280` bars/yr); `SAM = 55.2–238.0 B`; `3-Yr SOM = 11.0–51.0 B` (`8–30` bars) | Engineering estimate; `INT-001..050 = 0/50` field interviews completed |
| **Locked 9-Month Cash (`20% COO`)** | **`4,210.99 MT`** (`$14,050.69`) = `3,509.36 MT` direct + `701.63 MT` `20%` reserve (`909.59 MT` Ph1 + `3,301.41 MT` Ph2; `4,328.27 MT` Economic NRE incl. `98.74 MT` team in-kind + `1.20 MT` MOQ) | `5%` admin benchmark (`3,684.83 MT`) superseded; cite only as footnote if asked |
| **Row 6 Marketing & `FKM` Mold** | Row 6 (`9-Mo`) = **`0.00 MT` cash** (`41.63 MT` `OHD-010` in Phase 3); Custom `FKM` mold (`MECH-006/007`) = **`0.00 MT` explicitly excluded** from Ph1+2 base budget | Phase 1+2 uses machined/stock `FKM` rings; mold awaits `samentejarat.com` quote before Ph3 |
| **OpEx, Cash Flow & Break-Even** | Fixed OpEx: `1,260.00 MT` Y1 (`105 MT/mo`), `1,638.00 MT` Y2 (`+30%`); Y1 Cash Trough: `-1,011.62 MT` (Base `4` bars) / `-1,538.40 MT` (Cons `2` bars); OpEx BEP = `4` bars/yr (`2` localized); NRE BEP = `11` bars (M26 List) / `6` bars (Localized B2B) | OpEx is operational assumption (`۱۴۰۵/۰۹/۱۷` review), pending signed lease & payroll |
| **Phase 3 Pilot-10 Budget** | **`11,438.28 MT`** (`Gate-7` contingent); 3-Phase Cash Total = `15,649.27 MT` | Triggered only after Ph1+Ph2 hardware & A/B trial gates pass |

---

## 2. Master 6-Member Timeline & Pacing Rules

### 2.1 Pacing & Discipline Rules
1. **Equal Individual Assessment (`3:00` Per Member):** Course grading evaluates each member individually (`Startup_Guidelines_Phases_1-3.md`). Every member owns an **exact `180 s` (`3:00`)** live speaking window.
2. **Warnings Built Into Presenter HUD (`H` key):**
   - `0:30` remaining (`2:30` elapsed in slot) → Timer turns **Amber**.
   - `0:00` remaining (`3:00` elapsed in slot) → Timer turns **Red** (speaker must execute the handoff sentence immediately).
3. **Handoff Inside Budget:** The final 5–8 seconds of each slot are reserved for a spoken transition naming the next speaker and topic.
4. **Radical Transparency Mandate:** Because `0/12` lab/shop tests and `0/50` customer interviews have been executed as of `۱۴۰۵/۰۹/۱۲`, **CPO, CTO, CMO, and COO** must explicitly distinguish *analytical simulation / engineering model* from *upcoming physical validation* — never imply prototype test completion.
5. **Q&A Protocol:** Repeat every jury question aloud before answering; the primary owner answers first (calling `B1–B8` via the `B` key if numbers or equations are requested), and teammates only supplement when invited.

### 2.2 Master Timeline Table (`00:00` to `18:00`)

| Window | Duration | Presenter & ID | Role | Slides Owned | Narrative Function & Weight | Backup Slides Owned |
| :---: | :---: | :--- | :---: | :--- | :--- | :---: |
| **`00:00–01:30`** | `90 s` | **Sina Sharifi** (`810603264`) | `CEO` | **Slide 01** (`30 s`)<br>**Slide 02** (`60 s`) | Opening hook, UT/CAST identity, 6-member roadmap & role framing | `B7` |
| **`01:30–04:30`** | `180 s` | **Saghi Asadi** (`810603211`) | `CPO` | **Slide 03** (`180 s`) | Industrial chatter pain, why passive/active tools fail, current TRL 2–3 honesty | `B5` |
| **`04:30–07:30`** | `180 s` | **Amirali Navidi** (`810603319`) | `CTO` | **Slide 04** (`180 s`) | `Set B` SAVD mechanical architecture, `FFT` flange guide & `-78.2%` FRF / `4.80×` SLD simulation targets | `B1`, `B6`, `B8` |
| **`07:30–10:30`** | `180 s` | **Tahmineh Abouei** (`810603204`) | `CMO` | **Slide 05** (`90 s`)<br>**Slide 06** (`90 s`) | Buying triad (User/Buyer/Decision-Maker), entry wedge & Iran `TAM/SAM/SOM` sizing | — |
| **`10:30–13:30`** | `180 s` | **Anahita Kakavand** (`810603291`) | `CBDO` | **Slide 07** (`95 s`)<br>**Slide 08** (`85 s`) | 5-criterion competitor matrix (`Sandvik/MAQ/KM4X63/PZT`), revenue model, `40/60` terms & localization `COGS` drop | `B4` |
| **`13:30–16:30`** | `180 s` | **Mohammad Besharat** (`810602279`) | `COO` | **Slide 09** (`95 s`)<br>**Slide 10** (`85 s`) | Locked `4,210.99 MT` (`20% COO`) allocation, `Row 6` & `FKM` exclusions, 9-month gated roadmap to `Ph3` | `B2`, `B3` |
| **`16:30–18:00`** | `90 s` | **Sina Sharifi** (`810603264`) | `CEO` | **Slide 11** (`60 s`)<br>**Slide 12** (`30 s`) | Team accountability matrix, synthesis of `909.59 MT` de-risking gate, closing & Q&A invitation *(total CEO = `90+90 = 180 s`)* | `B7` |

---

## 3. Detailed Slide-by-Slide Presentation Guide (`Slides 01–12`)

> **How to use this section:** The **On-Screen Minimal Text** is ALL that appears on the 16:9 white slide (`Rule of 6`). The **Detailed Spoken Explanation** goes inside `data-speaker-notes` for rehearsal in the Presenter HUD (`H`) and guides what each member actually says aloud on stage.

---

### Slide 01 — Cover (`جلد`)
- **Presenter:** Sina Sharifi (`CEO`, `810603264`) | **Window:** `00:00–00:30` (`30 s`)
- **Core Objective:** Establish institutional credibility (University of Tehran, Mechanical Engineering, CAST), product identity (**Mirasa SAVD — Set B**), and team completeness (`6` members + IDs).
- **On-Screen Minimal Text (White Canvas):**
  - Title: `میله هوشمند میراسا (Mirasa SAVD)`
  - Subtitle: `ارزیابی فاز دوم | مدل Set B`
  - Metadata lines (max 6 words/line):
    1. `دانشگاه تهران؛ دانشکده مکانیک؛ مرکز CAST`
    2. `سینا شریفی (810603264)، امیرعلی نویدی (810603319)`
    3. `محمد بشارت (810602279)، ساقی اسدی (810603211)`
    4. `تهمینه ابویی (810603204)، آناهیتا کاکاوند (810603291)`
    5. `مدیرعامل: سینا شریفی، استاد: دکتر یوسفی‌کما`
    6. `تاریخ مبنا: ۱۴۰۵/۰۹/۱۲ (2026-12-03)`
- **Detailed Spoken Explanation (`30 s`):**
  - **Beat 1 (`0:00–0:15`):** Greet Dr. Yousefi-Koma, teaching assistants, and industry judges respectfully. Introduce **Mirasa (میراسا)**: an industrial smart turning/boring bar with a **Semi-Active Tunable Vibration Damper (`SAVD`)** built for heavy-shaft machining.
  - **Beat 2 (`0:15–0:30`):** State the single baseline anchor upfront: *"All technical models, market bounds, and financials presented today are synchronized on our frozen 960 mm Set B geometry and pricing baseline of `۱۴۰۵/۰۹/۱۲` (`299,700 Toman/USD`)."* Advance to Slide 02.

---

### Slide 02 — Agenda & Member Roles (`فهرست ارائه و نقش اعضا`)
- **Presenter:** Sina Sharifi (`CEO`, `810603264`) | **Window:** `00:30–01:30` (`60 s`)
- **Core Objective:** Frame the 18-minute story arc (Engineering Pain & Solution -> Market & Revenue -> Capital, Roadmap & Team) and introduce every presenter by name and functional ownership.
- **On-Screen Minimal Text:**
  - Title: `فهرست ارائه و نقش اعضا`
  - 6 progressive lines (`Step 1–3` or `Step 1–6` clean reveal):
    1. `مسئله کارگاهی (ساقی اسدی، CPO)`
    2. `راه‌حل SAVD (امیرعلی نویدی، CTO)`
    3. `مشتری و بازار (تهمینه ابویی، CMO)`
    4. `رقبا و درآمد (آناهیتا کاکاوند، CBDO)`
    5. `سرمایه، نقشه راه (محمد بشارت، COO)`
    6. `تیم و جمع‌بندی (سینا شریفی، CEO)`
- **Detailed Spoken Explanation (`60 s`):**
  - **Beat 1 (`0:30–0:55`):** Explain the logic of the deck: First (`40%` technical weight), **Saghi Asadi (`CPO`)** defines the industrial chatter bottleneck in Iranian heavy CNC shops, and **Amirali Navidi (`CTO`)** presents our `Set B` tunable damper and `FFT` operator guide.
  - **Beat 2 (`0:55–1:22`):** Second (`60%` commercial weight), **Tahmineh Abouei (`CMO`)** maps the customer buying triad and Iran market sizing, **Anahita Kakavand (`CBDO`)** breaks down competitor pricing and unit economics, and **Mohammad Besharat (`COO`)** locks the `4,210.99 MT` capital budget and gated 9-month roadmap before I close with team accountability.
  - **Handoff Cue (`1:22–1:30`):** *"Let us start directly on the shop floor with why heavy machining fails today — Saghi, please take the floor."*

---

### Slide 03 — Section 1/9: Problem (`مسئله: چتر در تراشکاری طویل`)
- **Presenter:** Saghi Asadi (`CPO`, `810603211`) | **Window:** `01:30–04:30` (`180 s`)
- **Core Objective:** Make the judges *feel* the physical and financial cost of regenerative chatter on long-overhang heavy shafts (`L/D >= 6`), prove why existing passive and active alternatives fail in Iranian workshops, and transparently anchor Mirasa's current pre-prototype status.
- **On-Screen Minimal Text + Visual:**
  - Title: `مسئله: چتر در تراشکاری طویل`
  - Left/RTL Bullets (6 lines, revealed in 3 steps):
    1. `چتر در شفت‌های طویل (L/D>=6)`
    2. `شکست سریع اینسرت، افت صافی سطح`
    3. `کاهش اجباری عمق برش و بهره‌وری`
    4. `دمپر پسیو وارداتی: گران و تک‌فرکانسه`
    5. `پیزوالکتریک فعال: آسیب‌پذیر زیر براده، کولانت`
    6. `وضعیت فعلی: هنوز آزمایشگاهی نشده است`
  - Right Visual: Clean minimalist vector schematic of a cantilevered `L/D = 8` (`640 mm` overhang) boring bar deflecting under regenerative cutting force vs. unstable chatter surface ripples (`Ra` degradation).
- **Detailed Spoken Explanation (`180 s`):**
  - **Step 1 (`1:30–2:25` — The Shop-Floor Pain, Lines 1–3):** Explain heavy turning/boring in power-plant, oil & gas, and marine workshops (turbine shafts, hydraulic cylinders, stepped forged axles). Because these parts have steps, shoulders, and keyways, operators cannot continuously support them with a steady rest; the tool overhang stretches to `L/D >= 6` (up to `L/D = 8`). Regenerative **chatter** erupts—the tool vibrates against the wavy surface left by the previous spindle revolution. Consequences: ruined surface roughness (`Ra`), shattered carbide inserts, accelerated wear on `10–100 billion Toman` CNC spindles, and scrapped high-value forged shafts. Operators are forced to cut feed and depth of cut drastically, killing machine throughput.
  - **Step 2 (`2:25–3:40` — Why Existing Solutions Fail, Lines 4–5):** Explain the two market extremes:
    1. *Imported Passive Dampers (e.g., Sandvik Silent Tools):* Tuned at the factory to a single fixed natural frequency. The moment the operator changes overhang (`L/D = 7` vs `8`), turret clamping stiffness, or workpiece alloy, the damper detunes—plus under sanctions, a single `Ø60` used bar costs `2,098 MT` and new bars exceed `13,600 MT`.
    2. *Pure Monitoring Boxes (Tavator/AriaGuard):* Only alarm on vibration; they generate zero damping force.
    3. *Academic Full-Active Piezo (`PZT`) Bars:* Require high-voltage amplifiers, delicate eddy-current gap probes, and expensive `FPGA` boards—and fail quickly under hot metal chips and pressurized coolant.
  - **Step 3 (`3:40–4:22` — Honest Current State, Line 6):** Deliver the mandatory transparency statement clearly: *"To be completely transparent with the jury, as of `۱۴۰۵/۰۹/۱۲`, Mirasa is at TRL 2–3: our `Set B` mechanics and dynamical models are complete, while physical machining (`0/12` lab tests) and field interviews (`0/50`) have not yet been executed."*
  - **Handoff Cue (`4:22–4:30`):** *"So how do we get tunable damping without fragile piezo electronics inside the cut? Amirali will now walk through Mirasa's `Set B` architecture."*
- **Backup Link:** `B5` (if jury challenges test/interview readiness early).

---

### Slide 04 — Section 2/9: Solution (`راه‌حل: SAVD با راهنمای FFT`)
- **Presenter:** Amirali Navidi (`CTO`, `810603319`) | **Window:** `04:30–07:30` (`180 s`)
- **Core Objective:** Explain the internal physics of Mirasa's `Set B` tunable tungsten-viscous-elastomer damper, show why the rear-flange comb-filtered `FFT` sensor solves the human-tuning and coolant-survivability problems, and present the exact analytical simulation targets (`-78.2%` FRF, `4.80×` SLD).
- **On-Screen Minimal Text + Visual:**
  - Title: `راه‌حل: SAVD با راهنمای FFT`
  - Right/RTL Bullets (6 lines, revealed in 3 steps):
    1. `هسته تنگستن 2.986 kg (D=80mm)`
    2. `روغن 10,000 cSt؛ آب‌بند FKM`
    3. `تنظیم 130-210 Hz با پیچ M16x1.5`
    4. `لقی 0.75 mm (PTFE)، ضریب SF>=1.5`
    5. `حسگر فلنج عقبی با فیلتر FFT`
    6. `شبیه‌سازی: -78.2% FRF و 4.80x عمق`
  - Left Visuals (Tabbed/Stepped clean swap so there is zero clutter):
    - *Step 1:* `Phase 2/CAD/SAVD_Longitudinal_Section.jpg` (clean labeled Set B internal cutaway: `80×960 mm`, `Ø48×190 mm` bore, `W-Ni-Fe` core, `FKM` rings, `M16×1.5` preload rod).
    - *Step 2–3:* `Phase 2/Pitch_Deck_Prep/charts/chart_frf_2curve.png` (`Mirasa SAVD Set B` solid blue vs. `Uncontrolled Bar` dashed vermilion).
- **Detailed Spoken Explanation (`180 s`):**
  - **Step 1 (`4:30–5:35` — Mechanical Architecture `Set B`, Lines 1–4 + Cutaway):** Walk through the frozen `960 mm` `AISI 4140` body (`320 mm` clamped shank, `640 mm` `L/D = 8` overhang). Inside the front `Ø48×190 mm` honed cavity (`Ra <= 0.8 um`, preserving `87.04%` of local area moment of inertia `I`), sits our `2.986 kg` `W-Ni-Fe` tungsten heavy-alloy absorber (`18.0 g/cm³`, modal mass ratio `mu = 0.319` relative to `m_eq = 4.85 kg`). The core floats in `121.35 mL` of `10,000 cSt` PDMS silicone oil (`88%` fill) between dual `Viton/FKM` elastomer rings (`Shore 60A–80A`). A central `PTFE` guide sleeve enforces a `0.75 mm` radial squeeze-film gap with a `>= 1.5` safety factor (`0.50 mm` max safe stroke vs. `79.36 um` simulated RK4 stroke = `9.45×` margin).
  - **Step 2 (`5:35–6:35` — Why Semi-Active Tuning + Rear-Flange Sensor Works, Line 5):** Instead of putting fragile piezo stacks near hot chips, an operator turns the rear `M16×1.5` preload screw (`0–6 mm`, `4` turns via a `51102` thrust bearing and `Ø12 mm` pushrod) to compress the `FKM` rings, shifting stiffness `2.61×` (`1.99–5.20 MN/m`) and tuning the absorber continuously across **`130–210 Hz`** (strictly tightened in one direction to eliminate elastomer hysteresis). To remove operator guesswork, an `IP67` industrial accelerometer (`IEPE 786A`, transitioning to potted `ADXL1002`) clamps onto the **rear flange behind the chuck**—shielded from chips and coolant. An `STM32` runs a harmonic comb filter (`1×–12×` spindle harmonics) + `FFT` to isolate the true chatter frequency `f_c` and display the exact wrench turn setting.
  - **Step 3 (`6:35–7:22` — Analytical Simulation Evidence, Line 6 + FRF Chart):** Point to `chart_frf_2curve.png`: under `Sims 2007` optimal tuning (`133.82 Hz` against turret-compliant `f_1 = 140.0 Hz`, accounting for `±4%` FKM hysteresis and `40°C` PDMS viscosity), **our analytical simulation predicts a `-78.2%` drop in peak FRF compliance** (`6.06 -> 1.32 um/N`), a **`4.80×` increase in rated stable depth of cut** (`0.450` vs `0.094 mm` across `N_lobes = 80`), and **`-97.7%` RMS chatter decay in `0.084 s`** (`Ra = 1.03 um`). Emphasize clearly: *"These are analytical simulation targets (`savd_model.py`); validating tip-to-flange observability (`TEST-009`) and lab `FRF` (`TEST-001`) is our immediate Phase 1 gate."*
  - **Handoff Cue (`7:22–7:30`):** *"Strong physics only matters if workshops actually buy it—so who signs the check and how big is the Iranian market? Tahmineh will present our customer and market findings."*
- **Backup Links:** `B1` (Set B CAD dims), `B6` (2-DOF equations, `SLD`, `RK4`), `B8` (Comb-filter `FFT` & `M16×1.5` curve).

---

### Slide 05 — Section 3/9: Customer (`مشتری هدف و سه‌گانه خرید`)
- **Presenter:** Tahmineh Abouei (`CMO`, `810603204`) | **Window:** `07:30–09:00` (`90 s`)
- **Core Objective:** Show crystal-clear B2B industrial buying psychology (separating User, Buyer, and Decision-Maker), define the immediate beachhead customer segment, and state the main adoption barrier honestly.
- **On-Screen Minimal Text + Visual:**
  - Title: `مشتری هدف و سه‌گانه خرید`
  - 3-Column Triad Visual (clean white cards with top color accent, revealed across steps):
    - Card 1: **استفاده‌کننده (`User`)** — `اپراتور و سرپرست کارگاه` *(دغدغه: سهولت تنظیم، دوام زیر کولانت)*
    - Card 2: **خریدار (`Buyer`)** — `واحد تدارکات و بازرگانی` *(دغدغه: قیمت ریالی، تامین قطعات)*
    - Card 3: **تصمیم‌گیر (`Decision-Maker`)** — `مدیر تولید یا مالک` *(دغدغه: بازگشت سرمایه، کاهش ضایعات)*
  - Bottom 3 concise lines:
    - `اولویت ورود: کارگاه‌های چابک سنگین` (`تکنام پاسارگاد`، `ماشین‌ابزار پرشین`)
    - `تمایل پرداخت: کاهش ضایعات و توقف`
    - `مانع خرید: نیاز به دمو A/B`
- **Detailed Spoken Explanation (`90 s`):**
  - **Beat 1 (`7:30–8:15` — The B2B Buying Triad):** Explain why industrial tooling sales fail if you pitch only to one person. In Iranian heavy machining shops, three distinct roles control the order: (1) the **CNC Operator / Floor Supervisor** wants zero setup headaches and a rugged tool that survives coolant (`IP67`, clear wrench-turn readout); (2) **Procurement** rejects sanctioned Euro-priced tools with 12-week black-market lead times and prefers Rial invoicing and local service; (3) the **Plant Manager / Owner** approves capex only when scrap avoidance and spindle uptime pay back the bar within months.
  - **Beat 2 (`8:15–9:00` — Beachhead vs. Scale & Purchase Barrier):** State our two-tier customer focus: we enter first through **agile private heavy-machining workshops** (e.g., `Teknam Pasargad`, `Persian Machine Tool`) that have short approval cycles, then scale to tier-1 giants (`MAPNA TUGA`, `SADRA`, `Machine Sazi Arak`). Explicitly acknowledge the #1 buying barrier: no shop owner buys an unproven bar off a brochure—they require a **live matched `A/B` cutting demo** (`TEST-008`) on their own lathe. Transition smoothly to Slide 06.

---

### Slide 06 — Section 4/9: Market Evidence (`شواهد و اندازه بازار ایران`)
- **Presenter:** Tahmineh Abouei (`CMO`, `810603204`) | **Window:** `09:00–10:30` (`90 s`)
- **Core Objective:** Present bottom-up `TAM`, `SAM`, and 3-year `SOM` bounds priced in both Direct-B2B and Channel List tiers, cite the `Rentech` industrial base, and disclose `0/50` interview status honestly.
- **On-Screen Minimal Text + Visual:**
  - Title: `شواهد و اندازه بازار ایران`
  - Left Visual: `Phase 2/Pitch_Deck_Prep/charts/chart_market_tam_sam_som.png` (2 series: `Direct-B2B` solid blue vs. `Channel List` hatched vermilion).
  - Right/RTL Bullets (5 lines):
    1. `TAM سالانه: 110.4-476.0 میلیارد (80-280)`
    2. `SAM: 55.2-238.0 میلیارد تومان (L/D>=6)`
    3. `SOM سه‌ساله: 11.0-51.0 میلیارد (8-30)`
    4. `مبنا: Rentech در نرخ B2B/لیست`
    5. `مصاحبه میدانی: 0 از 50 تکمیل‌شده`
- **Detailed Spoken Explanation (`90 s`):**
  - **Beat 1 (`9:00–9:55` — Bottom-Up Funnel & Dual Pricing):** Explain the bottom-up sizing anchored to the `Rentech` directory (`561` heavy industrial machining shops):
    - **`TAM` (`80–140` active heavy-turning firms, `1–2` bars/yr = `80–280` bars):** `110.4–476.0 billion Toman/yr` across `Direct-B2B (1,380.36 MT)` to `Channel List (1,700.08 MT)`.
    - **`SAM` (shops routinely turning `L/D >= 6` at large diameters):** `55.2–238.0 billion Toman/yr` (`40–70` target plants).
    - **`3-Year SOM` (`8–30` bars cumulative across `8–15` pilot/early adopters):** `11.0–51.0 billion Toman` — intentionally conservative (`24` bars in our Base 3-year plan: `4 / 8 / 12`; `8` bars in our Conservative floor: `2 / 3 / 3`).
  - **Beat 2 (`9:55–10:22` — Field Transparency):** State clearly: *"These market counts are engineering estimates from industry directories and `Financials.xlsx`; `0 of 50` structured customer interviews (`INT-001..050`) are completed so far, and executing those calls plus `SetadIran`/MAPNA tender mining is our Month 1–3 commercial priority."*
  - **Handoff Cue (`10:22–10:30`):** *"Now that the addressable market is clear, how do we beat imported incumbents on price and service—and how do we make money per bar? Anahita will cover competition and revenue."*

---

### Slide 07 — Section 5/9: Competitors & Advantage (`مقایسه رقبا و مزیت رقابتی`)
- **Presenter:** Anahita Kakavand (`CBDO`, `810603291`) | **Window:** `10:30–12:05` (`95 s`)
- **Core Objective:** Deliver a rigorous 5-criterion competitor comparison (`Price`, `Performance`, `Service`, `Limitations`, `Availability`) backed by real landed `2.00×` import numbers—never vague claims like "no competitors".
- **On-Screen Minimal Text + Visual:**
  - Title: `مقایسه رقبا و مزیت رقابتی`
  - Clean 5-row Booktabs Table (`>= 20 pt` / `27 px`, Mirasa column subtly highlighted):
    - Columns: `معیار` | `میراسا (SAVD Set B)` | `پسیو (Sandvik/Seco/ISCAR)` | `تنظیم‌پذیر (MAQ/KM4X63)` | `فعال (PZT)`
    - Rows: `قیمت` | `کارایی` | `خدمات` | `محدودیت‌ها` | `دسترسی` *(exact cells from `PITCH_DECK_SLIDE_BY_SLIDE_SPEC.md`)*
- **Detailed Spoken Explanation (`95 s`):**
  - **Beat 1 (`10:30–11:15` — Price Umbrella Under `100%` Sanctions Burden):** Highlight row 1 (*Price*) and row 5 (*Availability*). Because European and US tooling faces the same `2.00×` (`+100%`) landed import multiplier (freight, `40% CIF` customs, `24%` FX spread, `15%` broker risk), even a **used** `Ø60 mm Sandvik 570-3C` bar lands at **`2,097.89 MT`** in Iran—**`23.4%` more expensive** than a brand-new `Ø80 mm` Mirasa at full List (`1,700.08 MT`) and **`52%` above** our Direct-B2B price (`1,380.36 MT`). A new small-diameter `Ø25 mm Sandvik` lands at `13,665 MT` (`8×` Mirasa).
  - **Beat 2 (`11:15–12:05` — Technical, Service & Honest Limitation Wedge):** Contrast *Performance & Service*: `Sandvik Silent Tools` are sealed at a fixed frequency with zero local repair in Iran; `MAQ AB` tops out at `<= 60 mm` as a black-box unit; `Kennametal KM4X63` lacks any sensor display; and `PZT` active bars die under shop coolant. Mirasa delivers `130–210 Hz` tunability, local `PDMS` recharge/calibration, and `FFT` operator guidance—while honestly noting in the *Limitations* row that **Mirasa has not yet been field-tested (`0/12`)**. *(Be ready with `B4` if asked about `US3447402A` / `KM4X63` FTO).*

---

### Slide 08 — Section 6/9: Initial Revenue Model (`مدل اولیه درآمد و COGS`)
- **Presenter:** Anahita Kakavand (`CBDO`, `810603291`) | **Window:** `12:05–13:30` (`85 s`)
- **Core Objective:** Explain unit pricing, `40%/60%` payment terms, revenue timing (Month 10), and why transitioning from `100%` import COGS (`924.84 MT`) to localized COGS (`485.28 MT`) makes Mirasa resilient against sanctions.
- **On-Screen Minimal Text + Visual:**
  - Title: `مدل اولیه درآمد و COGS`
  - Left Visual: `Phase 2/Pitch_Deck_Prep/charts/chart_cogs_localization_2bar.png` (`924.84 MT` vs. `485.28 MT`, `-47.5%`).
  - Right/RTL Bullets (6 lines):
    1. `COGS مبنای واردات: 924.84 MT`
    2. `فروش مستقیم B2B: 1,380.36 MT`
    3. `قیمت لیست کانال: 1,700.08 MT`
    4. `زمان رسیدن به درآمد: ماه 10`
    5. `وصول: 40% پیش‌پرداخت، 60% تحویل`
    6. `سربه‌سر عملیاتی: 4 میله سالانه`
- **Detailed Spoken Explanation (`85 s`):**
  - **Beat 1 (`12:05–12:45` — Unit Pricing & Cash Collection, Lines 1–6):** Under our conservative `100%` import baseline (`Batch-10`), one `Set B` bar costs **`924.84 MT`** (`$3,085.89`), where **`95.7%` (`884.86 MT`)** comes from imported tungsten + foreign electronics and **`47.8%` (`442.43 MT`)** is pure import surcharge. We price at **`1,380.36 MT` Direct-B2B** (passing the `18%` distributor discount directly to early industrial buyers while keeping `414.11 MT` unit contribution) or **`1,700.08 MT` Channel List**. First commercial revenue starts in **Month 10** (start of Phase 3), collected **`40%` upfront PO advance + `60%` upon delivery** to limit Year-1 working-capital troughs. Annual fixed-cost break-even (`OpEx = 1,260 MT`) is just **`4` bars/year**.
  - **Beat 2 (`12:45–13:22` — The `-47.5%` Localization Lever, Chart):** Point to the chart: by shifting from machined raw `W-Ni-Fe` billets to **near-net sintered `W-Ni-Fe`** and replacing the imported `$325` `IEPE 786A` probe with our **in-house potted `ADXL1002` sensor (`$198` FOB)**, unit COGS drops **`-47.5%` to `485.28 MT`**, lifting Direct-B2B net margin from `30%` to **`61.8%`** and cutting annual OpEx break-even to **`2` bars/year**.
  - **Handoff Cue (`13:22–13:30`):** *"How much capital do we need to reach Month 10 without over-spending upfront, and how is it gated? Mohammad will break down our locked budget and roadmap."*
- **Backup Link:** `B4` (`FTO` & `OFAC`).

---

### Slide 09 — Section 7/9: Capital Need & Use of Funds (`نیاز سرمایه و محل مصرف`)
- **Presenter:** Mohammad Besharat (`COO`, `810602279`) | **Window:** `13:30–15:05` (`95 s`)
- **Core Objective:** Present the single locked 9-month seed ask (**`4,210.99 MT`** with `20%` COO reserve), exact cost breakdown totaling 100%, explicit budget exclusions (`Row 6 = 0.00 MT`, `FKM` mold excluded), and UT lab non-cash leverage (`5,676.32 MT`).
- **On-Screen Minimal Text + Visual:**
  - Title: `نیاز سرمایه و محل مصرف`
  - Left Visual: Clean 4-segment horizontal stacked allocation bar or proportional KPI strip (`Materials 3,006.75` | `Mfg/Team/Test 420.35` | `Other Direct 82.26` | `20% Reserve 701.63` = `4,210.99 MT`) + side-by-side Phase 1 (`909.59 MT`) vs Phase 2 (`3,301.41 MT`) gate callout.
  - Right/RTL Bullets (6 lines):
    1. `بودجه قفل‌شده 20%: 4,210.99 MT`
    2. `مستقیم 3,509.36 + ذخیره 701.63 MT`
    3. `مواد و واردات: 3,006.75 MT`
    4. `ساخت، تیم و تست: 420.35 MT`
    5. `بازاریابی ۹ماهه: 0.00 MT (41.63 Ph3)`
    6. `قالب FKM: خارج از بودجه پایه`
- **Detailed Spoken Explanation (`95 s`):**
  - **Beat 1 (`13:30–14:25` — The Locked `4,210.99 MT` Number & Breakdown):** State the single unified ask clearly: *"We request **`4,210.99 MT`** (`$14,050.69` at `299,700 Toman/USD`) over 9 months, locked on our realistic `20%` engineering & import reserve (`3,509.36 MT` direct cash + `701.63 MT` reserve)."* Explain why `85.7%` of direct cash (`3,006.75 MT`) sits in **Row 2 (Special Materials & Imports)** for `1 PoC + 2 ENG + 1 IND` bars under `100%` landed tariffs, while local machining, hourly team cash, and tests account for `420.35 MT` (plus `82.26 MT` overhead/R&D). Highlight our massive university leverage: **`98.74 MT`** team in-kind labor + **`5,676.32 MT`** replacement value of UT Vibrations Lab equipment (`PCB` modal hammer, DAQ, accelerometers) avoids Capex.
  - **Beat 2 (`14:25–15:05` — Explicit Discipline & Exclusions, Lines 5–6):** Point out two disciplined exclusions: (1) **Row 6 Marketing** in the 9-month development budget is locked at **`0.00 MT` cash**—Months 8–9 discovery uses in-kind hours and pilot units, while **`41.63 MT` (`OHD-010`)** is scheduled in Phase 3; (2) **Custom `FKM` injection/compression mold tooling (`MECH-006/007`)** is **explicitly excluded (`0.00 MT`)** from Phase 1+2—prototyping uses machined stock rings until `samentejarat.com` issues a written proforma before Phase 3. Transition to Slide 10.
- **Backup Links:** `B2` (`BOM` & Localization), `B3` (3-Level Break-Even & `Y1` Monthly Cash Flow `chart_y1_cashflow_2curve.png`).

---

### Slide 10 — Section 8/9: Roadmap & Control Gates (`نقشه راه و گیت‌های کنترلی`)
- **Presenter:** Mohammad Besharat (`COO`, `810602279`) | **Window:** `15:05–16:30` (`85 s`)
- **Core Objective:** Show how capital is released in **milestone tranches** (`Phase 1 = 909.59 MT` -> `Go/No-Go` -> `Phase 2 = 3,301.41 MT` -> `Phase 3 = 11,438.28 MT`), protecting investor cash before ordering expensive tungsten.
- **On-Screen Minimal Text + Visual:**
  - Title: `نقشه راه و گیت‌های کنترلی`
  - Visual: Clean 4-phase horizontal milestone track (`M1–M2` -> `M3 [Gate 1: 909.59 MT]` -> `M4–M5` -> `M6–M7 [Gate 2]` -> `M8–M9 [3,301.41 MT]` -> `Ph3 [11,438.28 MT]`).
  - Concise Bullets (6 lines):
    1. `M1-M2: SolidWorks/FEA و استعلام (CTO/COO)`
    2. `M3: PoC و FRF (909.59 MT)`
    3. `M4-M5: شمش WHA، هونینگ، 2ENG+1IND`
    4. `M6-M7: شیکر ۸ساعته و برش A/B`
    5. `M8-M9: دمو، پایلوت (3,301.41 MT)`
    6. `Ph3: ۱۰ پایلوت (11,438.28 MT)`
- **Detailed Spoken Explanation (`85 s`):**
  - **Beat 1 (`15:05–15:45` — Phase 1 Risk-Buy-Down Gate `M1–M3`):** Explain why investors do **not** risk `4,211 MT` on Day 1. Phase 1 (`Months 1–3`) requires only **`909.59 MT`**: `CTO` completes native `SolidWorks/FEA/ADAMS` (`<5%` stiffness drop, `SF >= 2.0` pushrod buckling), `COO` locks written supplier proformas + `HS`-code customs rates, and `CTO/CPO` test a **steel/brass PoC absorber (`TEST-001` modal hammer FRF)** in UT's lab. Only if `TEST-001` proves `130–210 Hz` tunability and `>= 60%` FRF reduction do we pass **Gate 1** and purchase imported tungsten.
  - **Beat 2 (`15:45–16:22` — Phase 2 Validation & Phase 3 Scale `M4–M9+`):** Phase 2 (`Months 4–9`, **`3,301.41 MT`**) builds `2 Engineering + 1 Industrial Shielded` bars, passes 8-hour shaker & `20–60°C` thermal endurance (`TEST-005/006`), and proves real **A/B CNC workshop cutting (`TEST-008`)** plus `2–3` shop demos (`M8–M9`). Only after passing **Gate 7** do we enter Phase 3 (`10-unit Pilot`, `11,438.28 MT`) with `40%` customer advances capping Year-1 cash trough at `-1,011.62 MT`.
  - **Handoff Cue (`16:22–16:30`):** *"Executing these gates depends on clear individual ownership—Sina will close with our founding team accountability."*

---

### Slide 11 — Section 9/9: Team Summary (`تیم بنیان‌گذار و مسئولیت پاسخ‌گویی`)
- **Presenter:** Sina Sharifi (`CEO`, `810603264`) | **Window:** `16:30–17:30` (`60 s`)
- **Core Objective:** Present the official 6-member accountability table (names, student IDs, roles, concrete deliverables), demonstrating zero overlap and complete coverage of all 5 required startup functions.
- **On-Screen Minimal Text + Visual:**
  - Title: `تیم بنیان‌گذار و مسئولیت پاسخ‌گویی`
  - Clean 6-row Booktabs Table (`>= 20 pt` / `27 px`):
    - Columns: `نام و نام خانوادگی` | `شماره دانشجویی` | `سمت` | `حوزه پاسخ‌گویی و خروجی`
    - Rows: All 6 members (`سینا شریفی 810603264 CEO`, `امیرعلی نویدی 810603319 CTO`, `محمد بشارت 810602279 COO`, `ساقی اسدی 810603211 CPO`, `تهمینه ابویی 810603204 CMO`, `آناهیتا کاکاوند 810603291 CBDO`) — exact text from `PITCH_DECK_SLIDE_BY_SLIDE_SPEC.md`.
- **Detailed Spoken Explanation (`60 s`):**
  - **Beat 1 (`16:30–17:10`):** Summarize how the five official startup pillars map cleanly to six accountable owners: **Strategy & Fundraising (`CEO`: Sina Sharifi)** orchestrating `RFB` and investor/lab agreements; **Engineering & Product (`CTO`: Amirali Navidi** for `CAD/FEA/ADAMS/FFT`, **`CPO`: Saghi Asadi** for `RFP`, ergonomics & `TEST-001..012` protocols); **Operations & Finance (`COO`: Mohammad Besharat)** owning BOM, procurement & `Financials.xlsx`; and **Market & Commercial (`CMO`: Tahmineh Abouei** for `TAM/SAM/SOM` & brand, **`CBDO`: Anahita Kakavand** for competitors & B2B pilot pipeline).
  - **Beat 2 (`17:10–17:30`):** Deliver the closing synthesis: *"By staging **`909.59 MT`** in Phase 1 before committing **`3,301.41 MT`** in Phase 2, we validate physics and localization before scaling inventory."* Advance to Slide 12.

---

### Slide 12 — Closing (`تشکر و قدردانی`)
- **Presenter:** Sina Sharifi (`CEO`, `810603264`) | **Window:** `17:30–18:00` (`30 s`)
- **Core Objective:** Serene, minimalist closing card with contact email, UT CAST lab affiliation, and readiness for jury Q&A.
- **On-Screen Minimal Text (`data-hide-chrome="true"`):**
  - Title: `تشکر و قدردانی`
  - Body (4 centered lines):
    1. `سپاس از استاد و داوران محترم`
    2. `آماده پاسخ‌گویی به پرسش‌های فنی-مالی`
    3. `ایمیل سرگروه: sharifi.s@ut.ac.ir`
    4. `آزمایشگاه: مرکز CAST دانشگاه تهران`
- **Detailed Spoken Explanation (`30 s`):**
  - Thank Prof. Yousefi-Koma, Eng. Mojarradi, Eng. Pourmand, and the jury panel. Invite questions across engineering, market, and financial tracks, reminding the team silently to repeat every question aloud before answering and jump to `B1–B8` via the `B` drawer when data is requested.

---

## 4. Backup Slides Guide (`Slides B1–B8` — Q&A Defense)

| Backup ID | Owner | Likely Jury Trigger Question | Key Visual / Asset | Crisp 20-Second Spoken Defense |
| :---: | :---: | :--- | :--- | :--- |
| **`B1`** | **Amirali (`CTO`)** | *"Why `80×960 mm`? Doesn't drilling `Ø48` weaken the bar?"* | `Phase 2/CAD/SAVD_Transverse_Section_AA.jpg` | `16 mm` wall preserves **`87.04%`** of solid `I` (`1 - (48/80)^4`); `W-Ni-Fe` (`18 g/cm³`) packs `2.986 kg` (`mu = 0.319`) inside `Ø48×190 mm`; `PTFE` bushing enforces `0.75 mm` radial gap (`SF >= 1.5`). Target FEA global stiffness drop `< 5%`. |
| **`B2`** | **Mohammad (`COO`)** | *"What happens to COGS if sanctions worsen, or how do you reduce `924.84 MT`?"* | `charts/chart_cogs_localization_2bar.png` | Baseline `924.84 MT` already includes `100%` landed burden (`47.8%` of COGS). Under `125%` severe stress, COGS rises to `1,035.45 MT` (`BEP = 15`). Switching to **near-net sintered `WHA`** + **potted `ADXL1002`** cuts COGS **`-47.5%` to `485.28 MT`** (`61.8%` net margin @ `1,380 MT`). |
| **`B3`** | **Mohammad (`COO`)** | *"How much cash do you lose in Year 1 before collecting from customers?"* | `charts/chart_y1_cashflow_2curve.png` | Three-level BEP: (1) `OpEx` `1,260 MT` Y1 / `1,638 MT` Y2 -> **`4` bars/yr** (`2` localized); (2) `NRE 4,328.27 MT` -> **`11` bars** (Month `26` List) or **`6` bars** (Year 2 Localized B2B); (3) Y1 Cash Trough with `40%` advance = **`-1,011.62 MT`** Base (`-1,538.40 MT` Cons). |
| **`B4`** | **Anahita (`CBDO`)** | *"Do you infringe `Sandvik`/`Kennametal` patents, and can you even import tungsten?"* | Clean FTO & Tariff Summary | `US3447402A` expired in `1986` (public domain). `KM4X63` and `MAQ` need formal Phase 3 FTO, while our defensible wedge is the **rear-flange comb-filtered FFT + LUT guide**. `W-Ni-Fe` (`>90% W`) is dual-use—modeled at `2.00×` landed cost via non-US sintering & customs broker screening (`LOG-001`). |
| **`B5`** | **Saghi (`CPO`)** | *"Have you cut metal or interviewed 50 workshops yet?"* | Structured `0/12` & `0/50` Status Matrix | **No—and we state that transparently.** As of `۱۴۰۵/۰۹/۱۲`, `0/12` physical tests and `0/50` field interviews are complete. Phase 1 (`909.59 MT`) executes `TEST-001..004` on a steel/brass PoC in UT's lab plus the first `15–30` screening calls *before* Phase 2 tungsten spend. |
| **`B6`** | **Amirali (`CTO`)** | *"Show the `Sims 2007` equations, SLD lobes, and time-domain settling."* | `charts/chart_sld_2curve.png` & `charts/chart_chatter_time_2curve.png` | `H(w) = z22/(z11*z22 - z12^2)` with `m1 = 4.85 kg`, `mu = 0.319`; `Sims 2007` gives `f_d = 133.82 Hz` (vs. Den Hartog `106.14 Hz`). Across `N_lobes = 80` (`300–1,200 RPM`), `b_lim` rises `4.80×` (`0.450` vs `0.094 mm`); `RK4` (`750 RPM, 0.22 mm`) cuts RMS `563.72 -> 13.09 um` (`-97.7%`) in `0.084 s` (`Ra = 1.03 um`). |
| **`B7`** | **Sina (`CEO`)** | *"Why did the `5%` budget (`3,684.83 MT`) change to `4,210.99 MT`, and why exclude `FKM` mold?"* | Gate Comparison (`Ph1+2` vs `Ph3`) | `5%` admin reserve underestimated sanctions/FX volatility; team locked **`20% COO` (`4,210.99 MT`)** across `RFB`, `Financials.xlsx`, and Pitch Deck. Row 6 cash is `0.00 MT` in 9-mo (`41.63 MT` in Ph3), and `FKM` mold (`MECH-006/007`) is excluded until a written `samentejarat.com` quote before Ph3 (`11,438.28 MT`). |
| **`B8`** | **Amirali (`CTO`)** | *"Won't spindle gearbox noise ruin a rear-flange sensor, and how repeatable is Viton?"* | `Phase 2/Simulations/path1_fft_reduction.png` & `path3_operator_tuning_curve.png` | Comb filter notches `1×–12×` spindle harmonics (`±2 Hz`), suppressing `5× = 62.5 Hz` gearbox peaks by `-61.2 dB` to isolate `f_c = 146.2 Hz`. Unidirectional tightening (`0.29` turns for `L/D=8`, `1.62` turns for `L/D=7`) eliminates Viton's `±3.5%` hysteresis loop; `TEST-009` verifies tip-to-flange SNR in Phase 1. |
