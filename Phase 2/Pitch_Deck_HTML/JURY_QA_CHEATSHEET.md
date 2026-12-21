# Mirasa (میراسا) — Jury Q&A Skimming Cheatsheet (`Q1–Q8`)

> **Usage:** Keep this Markdown open on your laptop/phone during Q&A defense instead of maintaining extra backup slide files. Repeat every question aloud before answering; the primary owner responds first using the crisp 20-second numbers below.  
> **Synced Baseline:** `۱۴۰۵/۰۹/۱۲` (`2026-12-03` | FX `299,700 Toman/USD`) & `۱۴۰۵/۰۹/۱۷` (`OpEx` Review).

---

## Quick Index

| ID | Topic | Primary Owner | Key Reference Files |
| :---: | :--- | :--- | :--- |
| **`Q1`** | Frozen `Set B` Geometry & Local Inertia Retention | **ا. نویدی** (`CTO`) | `Phase 2/CAD/SAVD_Transverse_Section_AA.jpg`, `README_CAD_SET_B.md` |
| **`Q2`** | `BOM`, `100%` Import Burden & Localization Cost-Down | **م. بشارت** (`COO`) | `Financials.xlsx!BOM_COGS`, `Import_Sensitivity`, `chart_cogs_localization_2bar.png` |
| **`Q3`** | 3-Level Break-Even & `Y1` Monthly Cash Flow Trough | **م. بشارت** (`COO`) | `Financials.xlsx!Pricing_BreakEven_Scenarios`, `Y1_Monthly_CashFlow`, `chart_y1_cashflow_2curve.png` |
| **`Q4`** | Patent Freedom-to-Operate (`FTO`) & `OFAC` Tungsten Risk | **آ. کاکاوند** (`CBDO`) | `STARTUP_STATUS_AND_ROADMAP_REPORT.md §4`, `Market_Analysis §3-4` |
| **`Q5`** | Radical Validation Transparency (`0/12 TEST`, `0/50 INT`) | **س. اسدی** (`CPO`) | `Engineering_Validation_Status.md`, `Lab_Test_Logs/`, `Customer_Interviews/` |
| **`Q6`** | 2-DOF `FRF`, `Sims 2007` Tuning, `SLD` & `RK4` Settling | **ا. نویدی** (`CTO`) | `Phase 2/Simulations/savd_model.py`, `chart_sld_2curve.png`, `chart_chatter_time_2curve.png` |
| **`Q7`** | Financial Gates (`Ph1+2` vs `Ph3`) & `FKM` Mold Exclusion | **س. شریفی** (`CEO`) | `Financials.xlsx!9Month_Allocation`, `RFB-Mirasa-1405-09` |
| **`Q8`** | Rear-Flange `IP67` Sensor, `FFT` Comb Filter & Hysteresis | **ا. نویدی** (`CTO`) | `path1_fft_reduction.png`, `path3_operator_tuning_curve.png` |

---

## `Q1` · Frozen `Set B` Geometry & Hollow-Bore Stiffness (`ا. نویدی`, CTO)
- **Likely Question:** *"Doesn't boring a `Ø48 mm` cavity inside an `Ø80 mm` bar weaken stiffness too much?"*
- **Crisp Answer:**
  - Body (`AISI 4140 / 1.7225`): `D = 80.0 mm`, `L_total = 960.0 mm` (`640 mm` overhang / `L/D = 8` + `320 mm` clamped shank / `4D`).
  - Internal cavity (`Ø48.0 × 190.0 mm`, `Ra <= 0.8 um`, `16.0 mm` wall): preserves **`87.04%`** of the solid circular area moment of inertia ($1 - (48/80)^4 = 0.8704$), plus a `Ø12.0 mm` rear passage (`MECH-014` pushrod).
  - Absorber (`W-Ni-Fe`, `95W-3.5Ni-1.5Fe`, `18.0 g/cm³`): finished `Ø40.0 × 132.0 mm`, **`m_d = 2.986 kg`** net (`mu = 0.319` relative to `m_1 = 4.85 kg`, `f_1 = 140.0 Hz` with turret compliance).
  - Suspension & Clearance: `121.35 mL` `PDMS (10,000 cSt)` (`88%` fill), dual `Viton/FKM` rings (`OD 47 / ID 13 / t = 10 mm`), central `PTFE` sleeve (`MECH-008`) holding **`0.75 mm`** radial gap (`SF >= 1.5`; `0.50 mm` max safe dynamic stroke vs. `79.36 um` simulated RK4 stroke = `9.45×` margin).
  - Target 3D FEA verification (`M1–M2`): global tip deflection increase `< 5%`.

---

## `Q2` · `BOM`, `100%` Import Burden & Localization Cost-Down (`م. بشارت`, COO)
- **Likely Question:** *"What happens to unit cost if sanctions tighten, and how do you bring `924.84 MT` down?"*
- **Crisp Answer:**
  - `100%` Import Baseline (`Batch-10`): **`COGS = 924.84 MT`** (`$3,085.89`), of which **`442.43 MT` (`47.8%`)** is pure import surcharge (`15%` freight + `40% CIF` customs + `24%` FX spread + `15%` broker = `2.00×` landed multiplier) and `95.7%` (`884.86 MT`) is tied to imported `WHA` + foreign electronics (`39.98 MT` local steel & machining).
  - Severe Sanctions Stress (`125%` burden): `COGS` rises to **`1,035.45 MT`** (`NRE BEP = 16` bars at `1,380.36 MT`).
  - **2-Lever Localization (`-47.5%` COGS):**
    1. Near-net sintered `W-Ni-Fe` (`$1,001 -> $545` FOB) -> `651.31 MT` (`-29.6%`).
    2. In-house potted industrial `ADXL1002` replacing `$325` `IEPE 786A` (`$198` total electronics FOB) -> `758.81 MT` (`-18.0%`).
    3. **Combined:** **`COGS = 485.28 MT`** (`$1,619.20`), lifting `Direct-B2B` (`1,380.36 MT`) net margin to **`61.8%`** and cutting NRE break-even to **`6` bars**.

---

## `Q3` · 3-Level Break-Even & `Y1` Monthly Cash Flow (`م. بشارت`, COO)
- **Likely Question:** *"How many bars must you sell to break even, and what is your Year-1 cash trough?"*
- **Crisp Answer:**
  - **Level 1 — Annual Fixed `OpEx` Coverage (`1,260.00 MT` Y1 [`105 MT/mo`: `55` rent + `50` payroll] / `1,638.00 MT` Y2 [`+30%`]):** **`4` bars/year** at List (`1,700.08 MT`) or Direct-B2B (`1,380.36 MT`); drops to **`2` bars/year** after localization.
  - **Level 2 — Full `NRE` Recovery (Live `Financials.xlsx` `4,757.42 MT` Economic NRE / `4,640.14 MT` Cash Ask):** **`12` bars** imported `Direct-B2B` (`414.11 MT/bar` net @ `30.0%` margin) or `List 30%` (`418.22 MT/bar`; Y3 cumulative surplus `+252.44 MT` @ `4/8/12`); **`7` bars** at `B2B` full list; drops to **`6` bars** (`5.57`) with localized `Direct-B2B` (`853.68 MT/bar` net @ `61.8%` margin, Year 2).
  - **Level 3 — Year-1 Cash Flow Trough (`40%` advance + `60%` on delivery):** **`-1,011.62 MT`** in Base (`4` bars, Y1 ending EBITDA `+412.88 MT`) and **`-1,538.40 MT`** in Conservative (`2` bars). Without customer advances (`0%` upfront), M1 trough deepens to `-3,854.71 MT`—so `>= 40%` PO deposit is mandatory.

---

## `Q4` · IP Freedom-to-Operate (`FTO`) & `OFAC` Tungsten Risk (`آ. کاکاوند`, CBDO)
- **Likely Question:** *"Do you infringe `Sandvik`/`Kennametal` patents, and can you legally source `95W` tungsten?"*
- **Crisp Answer:**
  - **Patent `FTO`:** Historic damped boring bar patent **`US3447402A`** expired in **`1986`** (public domain). Active commercial systems (**`Kennametal KM4X63`**, **`MAQ AB STMD`**) require formal `FTO` clearance before Phase 3 sales; Mirasa's defensible differentiation lies in the **rear-flange comb-filtered `FFT` + deterministic `M16×1.5` LUT guide**, not the elastomer damper alone.
  - **`OFAC` / Dual-Use (`>90% W`):** `ASTM B777` Class 3 tungsten triggers export controls on US channels (`mts@tungsten.com` is unexecutable). Procurement routes via **non-US powder metallurgy / near-net sintering** (China/Turkey/UAE transit) vetted by a licensed customs broker (`LOG-001`) and priced conservatively at **`2.00×` FOB**.

---

## `Q5` · Radical Validation Transparency (`س. اسدی`, CPO)
- **Likely Question:** *"Have you actually cut metal or interviewed 50 workshops yet?"*
- **Crisp Answer:**
  - **No — and we state that explicitly:** As of `۱۴۰۵/۰۹/۱۲`, **zero (`0`) prototypes** are machined, **`0 / 12` lab/field tests (`TEST-001..012`)** are executed, **`0 / 50` customer interviews (`INT-001..050`)** are logged, and written vendor proformas are pending (`Written_Supplier_Quotes/`).
  - **Why Phase 1 (`985.34 MT`) Exists:** Before committing `3.65 B` (`79%` of the 9-month cash ask) to the 3-unit Phase 2 batch and industrial `IEPE` electronics, Phase 1 builds **1 single `PoC` prototype** (`653.90 MT`, using local `ADXL345+ESP32` electronics + `1` `W-Ni-Fe` core) and runs Gate-1 validation inside a **commercial/LabsNet-priced vibrations lab** (`TEST-001` modal hammer FRF, `TEST-002..004` FKM/PDMS coupons, `TEST-009` tip-to-flange SNR; `29.38 MT` lab+shop direct, `5` lab hrs × `4.50 MT/hr`, zero free UT lab assumption) alongside the first `15–30` CNC workshop screening calls (`INT-001..030`) and content/brochure prep (`45.00 MT`).

---

## `Q6` · 2-DOF `FRF`, `Sims 2007`, `SLD` & `RK4` Dynamics (`ا. نویدی`, CTO)
- **Likely Question:** *"Show the governing equations, optimal tuning rule, and stability improvement."*
- **Crisp Answer:**
  - **2-DOF Tip Receptance:** $H(\omega) = \frac{z_{22}}{z_{11}z_{22} - z_{12}^2}$ with $m_1 = 4.85\text{ kg}$, $\phi_d = 0.72$, $\mu = 0.319$, $\zeta_1 = 0.022$, $\zeta_d \approx 0.22$ (`40°C` PDMS + Viton).
  - **`Sims (2007)` Chatter Optimum:** $r_{\text{Sims}} = \sqrt{\frac{\mu + 2 + \sqrt{2\mu + \mu^2}}{2(1+\mu)^2}} \implies f_{d,\text{Sims}} = 133.82\text{ Hz}$ (vs. Den Hartog `106.14 Hz`).
  - **Peak FRF & `SLD` (`N_lobes = 80`, `300–1,200 RPM`, `K_f = 1,800 MPa`, `SF = 1.5`):** Peak `|H(f)|` drops **`-78.2%`** (`6.06 -> 1.32 um/N`); rated stable depth of cut $b_{\text{lim}}$ rises **`4.80×`** (`0.094 -> 0.450 mm`).
  - **Time-Domain `RK4` (`750 RPM`, `b = 0.22 mm`):** RMS deflection drops **`-97.7%`** (`563.72 -> 13.09 um`) in **`0.084 s`**, yielding physical feed-mark roughness **`Ra = 1.03 um`** (`CNMG120408`).

---

## `Q7` · Financial Gates (`Ph1+2` vs `Ph3`) & `FKM` Exclusion (`س. شریفی`, CEO)
- **Likely Question:** *"Why did the budget increase from legacy `4,210.99 MT` (`3,684.83 MT` at `5%`) to `4,640.14 MT`, how do `Ph1/Ph2` split, and why exclude the `FKM` mold?"*
- **Crisp Answer:**
  - **Locked `20%` Reserve (Live-Synced in `Financials.xlsx` `2026-12-20`):** Direct Cash (`R1–R6`) = **`3,866.98 MT`** + `20%` reserve (`773.16 MT`) = **`4,640.14 MT` (`$15,482.62`)** (Economic NRE = `4,757.42 MT`; secondary `5% RFB` = `4,060.33 MT`). Changes vs. legacy `4,210.99 MT`: (1) **Row 5 re-priced at commercial/LabsNet lab rates** (`49 hr × 4.50 MT/hr + 43.3 shop-eq + 0.915 hard = 281.49 MT`, `+177.63 MT`) — unconfirmed `5.68 B` free UT lab claim removed; (2) **Row 6 9-month B2B advertising added** (`180.00 MT`: `45` content/brochure + `55` digital + `60` expo/3 demos + `20` ABM).
  - **Phase Split (`Ph1 + Ph2 = 4,640.14 MT`):** **Phase 1 (`M1–M3`) = `985.34 MT`** (`21%` of cash ask: `1 PoC` with `ADXL345+ESP32` + `1` `W-Ni-Fe` core `653.90 MT` + `5` commercial lab hrs `29.38 MT` + `45.00 MT` content/brochure + R&D/EQP/reserve) → Gate 1 (`FRF` pass) → **Phase 2 (`M4–M9`) = `3,654.81 MT`** (`79%`: `3` units [`2 ENG + 1 IND`] + `IEPE` industrial electronics + `44` commercial lab hrs `252.11 MT` + `135.00 MT` digital/expo/ABM) → **Phase 3 Pilot-10 = `11,547.03 MT`** (incl. `25` commercial lab hrs `134.70 MT`) funded by `40%` customer advance (`5.52 B` @ `1.38 B` B2B = `47.8% ≈ 48%`) + knowledge-based facility (`6.03 B = 52.2% ≈ 52%`).
  - **Post-UT-Aid Commercial Scope Defense (`Y1–Y3`):** Every R&D and Pilot-10 lab hour (`49` hrs Ph1+2 = `281.49 MT`; `25` hrs Ph3 = `134.70 MT`) is fully cash-budgeted at `4.50 MT/hr` commercial rate, and Ph1+2 machining/testing is outsourced at paid `SHOP_RATE`/`LAB_RATE` (workshop lease `55 MT/mo` starts in Y1 `OpEx = 1,260 MT/yr`). In commercial Y1–Y3 production, `BOM_COGS!OPS-TST = 0.31 MT` covers `1.33 hr` technician QC labor; end-of-line `FRF` QC is covered either by purchasing a basic modal hammer+DAQ kit (`~700–1,000 MT`) out of Y1/Y2 EBITDA or renting `1–2` external lab hrs/bar (`~4.5–9.0 MT/bar`, `< 1%` of `924.84 MT` COGS).
  - **Investor Deal (`SLIDE-11`):** **`25%` Preferred Seed Equity** for `4,640.14 MT` (`13.92 B` pre-money / `18.56 B` post-money), milestone-gated. Base 3-Yr Localized B2B illustrative return (`4/8/12` = `24` cumulative bars, `3%` warranty reserve, `2,129.4 MT` Y3 OpEx): `2.71 B` surplus share (`25% × [15.46 − 4.64] B`) + `8.11 B` equity (`25% × 4 × 8.11 B`) ≈ **`2.33×` MOIC** *(conditional forecast, not guaranteed)*.
  - **Exclusions:** Custom **`FKM` mold (`MECH-006/007`)** remains **`0.00 MT`** in Ph1+2 (machined/stock rings used until written `samentejarat.com` quote before Ph3).
  - **After-Sales (`SLIDE-08`):** `12-mo` mechanical warranty · `6-mo` paid `Viton/PDMS/FRF` service · `24 h` online / `72 h` on-site SLA (Tehran & Alborz) · Free operator training + spare kit.

---

## `Q8` · Rear-Flange Sensor, `FFT` Comb Filter & Hysteresis (`ا. نویدی`, CTO)
- **Likely Question:** *"Won't spindle gearbox noise drown out tip chatter at the rear flange, and is Viton repeatable?"*
- **Crisp Answer:**
  - **Sensor Protection:** Mounting `IEPE 786A` / potted `ADXL1002` (`IP67`) on the **rear flange behind the 3-jaw chuck** shields electronics from hot chips and high-pressure coolant.
  - **Harmonic Comb Filter (`STM32`):** Notches `1×..12×` spindle harmonics (`±2 Hz` band), suppressing the `5× = 62.5 Hz` gearbox peak by **`-61.2 dB`** so chatter `f_c = 146.2 Hz` stands out cleanly. (`TEST-009` measures real tip-to-flange coherence `H_tip/H_flange` in Phase 1).
  - **Hysteresis Control:** Elastomer `Viton/FKM` exhibits `±3.5%` loading/unloading hysteresis (`path3_operator_tuning_curve.png`); strict **unidirectional tightening** (`0.35` nominal / `0.29` tightening turns for `L/D = 8`, `1.62` turns for `L/D = 7`) ensures repeatable frequency lock.
