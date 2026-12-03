# Mirasa (میراسا) — Cost-Conflict, Pricing & Market Reconciliation Report

* **Document ID:** `CCR-SAVD-1405-02`
* **Monetary Base Date:** `۱۴۰۵/۰۹/۱۲` (`2026-12-03`)
* **Authoritative FX Rate:** `299,700 Toman / USD` (Free-market cash sell rate, `02_Exchange_Rates!B5`, `SRC-061`)
* **Frozen Engineering Baseline:** **Dimension Set B (`960 mm` Baseline)** — `D = 80 mm`, `L_total = 960 mm`, `Overhang = 640 mm (L/D = 8)`, `Shank = 320 mm (4D)`, internal bore `Ø48 × 190 mm` (`16 mm` wall), `W-Ni-Fe` core `Ø40 × 132 mm` (`m_d = 2.986 kg` at `18.0 g/cm³`; raw stock `Ø42 × 140 mm = 3.491 kg`), `121.35 mL` `10,000 cSt` PDMS oil, and `0.75 mm` radial gap via stepped bore / PTFE centering sleeve (`MECH-008`).

---

## 1. Executive Summary

During Phase 2 compilation, severe discrepancies emerged across four internal team workstreams — **Tahmineh Abouei (CMO)**, **Saghi Asadi (CPO)**, **Anahita Kakavand (CBDO)**, and **Mohammad Besharat (COO)** — regarding unit manufacturing cost (`COGS`), target selling price, imported competitor prices, and Iran market sizing (`TAM / SAM / SOM`).

Specifically, both early commercial selling prices (`110M Toman` by Tahmineh/Saghi and `$1,200 ≈ 359.64M Toman` by Anahita) fall dramatically below Mohammad Besharat's bottom-up batch-10 manufacturing cost (**`616.03M Toman` / `$2,055.47`** per unit), which would result in immediate negative gross margins of **`-460%`** and **`-71%`**, respectively.

This report documents every conflict side-by-side, establishes **Mohammad Besharat's `Cost_Research/` / `Startup_Sharifi_Ph2/Financials/Financials.xlsx`** as the sole financial baseline (paired with Anahita's `Rentech Digital` organization counts tagged as `[فرض پژوهش — نیازمند تایید میدانی]`), recommends **`1,132.40M Toman` (`30%` net margin)** as the base selling price, and provides an actionable BOM cost-reduction and RFQ closure roadmap.

---

## 2. Side-by-Side Reconciliation Matrix (All Four Authors)

| Metric / Assumption | Tahmineh Abouei (`CMO`)<br>`Archive/.../فاز دوم.docx` | Saghi Asadi (`CPO`)<br>`Ph2_TechnicalComparison-Assumptions.md` | Anahita Kakavand (`CBDO`)<br>`Archive/.../ph2.md` | Mohammad Besharat (`COO`)<br>`Cost_Research/` & `Financials.xlsx` | **Reconciled Project Baseline (`Startup_Sharifi_Ph2/`)** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Geometry Baseline** | Set A (`Ø80 × 900 mm`, `2.5 kg`, `250 mL`, `10,000 Stokes` typo) | Mixed (`900 mm`, `2.5 kg` text; `Ø48–52 mm` bore assumption) | Set A (`900 mm`, `Ø46`, `2.5 kg`) | **Set B (`960 mm`, `320 mm` shank, `Ø48×190`, `Ø40×132`, `2.986 kg @ 18.0 g/cm³`, `121.35 mL`)** | **Frozen Dimension Set B (`960 mm` Baseline)** across all docs, CAD notes, simulations & BOM |
| **Unit COGS (`D = 80 mm`)** | Not calculated | Not calculated | Not calculated | **`616.03M Toman`** (`$2,055.47`) Batch-10; **`630.13M Toman`** (`$2,102.53`) Single Unit; **`578.39M Toman`** Shared 1/5 Elec. | **`616.03M Toman`** (Batch-10 industrial reference; open items flagged `[نیازمند استعلام کتبی]`) |
| **Mirasa Selling Price** | **`110M Toman`** (`1.1B Rial`) — *5.6× below COGS* | Repeats **`110M Toman`** (Table 2-1 Row 1) | **`$1,200`** (`359.64M Toman` @ `299,700` FX) — *1.71× below COGS* | **`984.07M`** (`20%`), **`1,132.40M`** (`30%`), **`1,333.39M`** (`40%`), **`1,621.12M Toman`** (`50%`) *(after 18% channel + 3% warranty)* | **`1,132.40M Toman`** (`$3,778.44`) at **`30%` net margin** (`12`-unit NRE break-even) |
| **Imported Competitor Price (Iran)** | **`150–200M Toman`** (unsourced Sandvik/Seco estimate) | Repeats **`150–200M Toman`** (Table 2-1 Row 2); omits `KM4X63` | Cites `MAQ $1,148–$1,284` & `BIG 169,800 JPY` (small bars) | Observed `Sandvik 570-3C 25 430 CR` new = **`$22,798.38`** (`6,832.67 MT`); used `Ø60` eBay = **`$3,499.99`** (`1,048.95 MT`); new `Ø80` = `[نیازمند استعلام]` | Observed SKU benchmarks only; new `Ø80` import marked `[مبلغ: نیازمند استعلام کتبی واردکننده]` |
| **Iran `TAM` (Total Market)** | `2,500` units (`5,000` tools; `550B Toman` / `165B/yr`) — *unsourced* | Not modeled | `Rentech` base: **`80–140` orgs** (`80–280` tools/yr = `$96k–$336k`) | Re-priced on `1,132.40 MT`: **`90.6–317.1B Toman/yr`** (`80–280` tools) | **`80–140` orgs / `80–280` tools/yr = `90.6–317.1B Toman`** `[فرض پژوهش — نیازمند تایید میدانی]` |
| **Iran `SAM` (Serviceable)** | `875` units (`35%` TAM, `1,750` tools, `192.5B` / `57.8B/yr`) — *unsourced* | Not modeled | `Rentech` base: **`40–70` orgs** (`40–140` tools/yr = `$48k–$168k`) | Re-priced on `1,132.40 MT`: **`45.3–158.5B Toman/yr`** (`40–140` tools) | **`40–70` orgs / `40–140` tools/yr = `45.3–158.5B Toman`** `[فرض پژوهش — نیازمند تایید میدانی]` |
| **Iran `SOM` (3-Year Target)** | `12–15` (Y1) / `35–40` (Y2) / `75–85` (Y3) units (`120` tools, `13.2B` Y3) | Not modeled | `Rentech` base: **`8–15` customers** (`8–30` tools = `$9.6k–$36k`) | Re-priced on `1,132.40 MT`: **`9.1–34.0B Toman`** (`8–30` tools; Base `24` units recovers NRE at Month `27`) | **`8–15` customers / `8–30` tools = `9.1–34.0B Toman`** `[فرض پژوهش — نیازمند تایید میدانی]` |
| **9-Month Development Budget & Horizon** | `12-month` GTM roadmap; no budget model | Validation plan only | No budget model | Direct cash **`2,489.35M`**; **`2,613.81M`** (`5%` RFB); **`2,986.98M`** (`20%` COO); Economic **`3,104.26M`** (`$10,357.89`) | **`9-month`** horizon; **`2,613.81M Toman`** (`5%` RFB) / **`2,986.98M Toman`** (`20%` COO) |

---

## 3. Root-Cause Diagnosis of Each Conflict

### 3.1 Tahmineh Abouei (`110M Toman`, `150–200M` Import, `2,500 / 875 / 12–85` Market)
1. **Unfeasible Selling Price (`110M Toman`):** Derived top-down as an arbitrary `30–40%` discount off an outdated/unverified `150–200M Toman` imported bar assumption (`~$500–$667 USD` at `299,700` FX — which could barely buy a small solid HSS bar, never a damped `Ø80 mm` Sandvik/Seco bar). At `110M Toman`, every bar sold loses **`506.03M Toman`** on variable manufacturing cost alone.
2. **Unsourced Macro Shop Counts (`2,500 / 875 / 12–85`):** Extrapolated without a verifiable industrial directory or census citation.
3. **Timeline & Technical Unit Errors:** Used a `12-month` GTM schedule conflicting with `Mirasa_Guidelines.md`'s `9-month` Phase 1+2 plan, wrote `10,000 Stokes` (`100×` viscosity error vs `10,000 cSt`), inverted `L/D ≤ 6` (`L/D ≥ 6`), and cited the fabricated reference `TR-TUGA-VIB-1403`.

### 3.2 Saghi Asadi (`Ph2_TechnicalComparison-Assumptions`)
1. **Unreconciled Commercial Carryover:** Table 2-1 directly repeated Tahmineh's invalid `110M Toman` Mirasa price and `150–200M Toman` Sandvik import claim without cross-checking `Cost_Research/`.
2. **Competitor & Attribution Errors:** Omitted `Kennametal KM4X63 Tunable Bars` (critical prior art proving workshop mechanical tunability already exists alongside `US3447402A`), `Mitsubishi Dimple Bar`, and `Walter Accure·tec`, and misattributed Tahmineh's `10,000 Stokes` typo to Anahita.
3. **Valid Engineering Findings Retained:** Correctly established the scientific taxonomy (*Mechanically Tunable Passive DVA with Sensor Guidance*), `2.61×` Viton stiffness ratio risk (`25–35%` strain), `L/D = 8` turret-compliant frequency check, `m_eq ≈ 0.2427 · m_oh`, and `8-hour` thermal/seal testing.

### 3.3 Anahita Kakavand (`$1,200` Price & `Rentech` Shop Counts)
1. **Invalid `$1,200` Unit Price (`359.64M Toman`):** Anchored on small-diameter (`Ø6–Ø60 mm`) catalog prices for `MAQ STMD` (`$1,148–$1,284`) and `BIG DAISHOWA` modular heads (`169,800 JPY`), ignoring (a) the `~3×` material/machining scale-up to a `Ø80 × 960 mm` bar with `3.49 kg` raw `W-Ni-Fe` tungsten alloy, and (b) Iran's seven-layer import cost burden (`12%` freight, `10%` CIF duty, `7%` FX conversion fee, clearing, and broker risk = `134.63M Toman/unit`). Selling at `$1,200` yields a **`-256.39M Toman`** gross loss per unit.
2. **Salvageable Directory Anchor (`80–140 / 40–70 / 8–15`):** Grounded in `Rentech Digital` (`561` Iranian machine shops listed Apr 2026) plus captive turbine/marine/oil plants. While conversion assumptions remain unverified (`[فرض پژوهش — نیازمند تایید میدانی]`), the organization bounds (`TAM 80–140`, `SAM 40–70`, `SOM 8–15` / `8–30` tools over 3 years) provide a defensible, conservative denominator once re-priced via `Financials.xlsx`.

### 3.4 Mohammad Besharat (`Cost_Research/` & `Financials.xlsx`) — Sole Financial Authority
All unit costs, budgets, and pricing models in `Startup_Sharifi_Ph2/` are locked to Besharat's formula-verified model (`۱۴۰۵/۰۹/۱۲`, `FX = 299,700 Toman/USD`):

| Cost / Budget Line Item | USD Amount | Million Toman (`MT`) | Share / Formula Note |
| :--- | :---: | :---: | :--- |
| **Mechanical & Raw Materials (`MAT-001..003`, `MECH-001..020`, `6%` scrap)** | `$1,062.08` | `318.31` | `51.7%` of Batch-10 COGS (`W-Ni-Fe` alone = `300.07 MT` before import) |
| **Industrial Electronics (`IEPE 786A`, `STM32`, `ADC`, `AFE`, `IP67` display)** | `$483.38` | `144.87` | `23.5%` of Batch-10 COGS (`Shared 1/5 module` reduces COGS to `578.39 MT`) |
| **12-Stage Machining, Gun-Drilling, Honing & Setup** | `$58.07` | `17.40` | `2.8%` of Batch-10 COGS |
| **6-Stage Assembly & Line QC Testing** | `$2.72` | `0.82` | `0.1%` of Batch-10 COGS |
| **Imports (`12%` freight, `10%` CIF duty, `7%` FX fee) & Local Overhead** | `$449.22` | `134.63` | `21.9%` of Batch-10 COGS |
| **Total Batch-10 Unit COGS (`D = 80 mm`, Set B)** | **`$2,055.47`** | **`616.03`** | Single industrial unit = **`630.13 MT`** (`$2,102.53`) |
| **9-Month Direct Cash Budget (RFB Rows 1–6)** | `$8,306.13` | `2,489.35` | `R&D 82.26`, `Mat/Elec 1,986.74`, `Mach 133.12`, `Team 183.36`, `Tests 103.87`, `Mktg 0.00 [TBD]` |
| **9-Month Total Cash Budget (`5%` RFB Contingency)** | **`$8,721.44`** | **`2,613.81`** | Ph1 `576.02 MT` + Ph2 `2,037.80 MT` (`124.47 MT` contingency) |
| **9-Month Total Cash Budget (`20%` COO Contingency)** | `$9,966.56` | `2,986.98` | Ph1 `658.24 MT` + Ph2 `2,328.73 MT`; Economic NRE w/ `35%` in-kind = **`3,104.26 MT`** |
| **Phase 3 Pilot-10 Cash Budget / 3-Phase Total Cash** | `$25,800.69` / `$35,767.25` | `7,732.47` / `10,719.44` | Pilot-10 production & DFM in Phase 3 |

---

## 4. Concrete, Actionable Recommendations

### 4.1 Pricing Strategy: Adopt `1,132.40M Toman` (`30%` Net Margin) with Direct B2B Flexibility
Using Besharat's pricing equation — $P = \text{COGS} \big/ [(1 - m_{\text{net}})(1 - d_{\text{channel}}) - w_{\text{warranty}}]$ with $d_{\text{channel}} = 18\%$ and $w_{\text{warranty}} = 3\%$:
* **Set Official List Price at `1,132.40M Toman` (`$3,778.44`):** Generates **`278.57M Toman`** contribution per unit after channel/warranty reserves and recovers the entire **`3,104.26M Toman`** Phase 1+2 economic NRE at **`12` units** (Month `27` under the `24`-unit Base SOM trajectory; `40` units for full 3-phase recovery).
* **Capture Channel Margin on Direct Sales:** Because early Phase 2/3 B2B sales to Iranian machine shops (`تکنام پاسارگاد`, `پرشین`, `مپنا توگا`, `صدرا`) are executed directly by the Mirasa engineering sales team rather than through distributors, retaining the `18%` (`203.83M Toman`) channel discount allows offering **`10–15%` early-adopter pilot discounts** (`~960–1,020M Toman`) while **still preserving `~33–38%` net margin** (`300–350M Toman` unit contribution, dropping NRE break-even to **`9–10` units**).
* **Promote Multi-Bar Shared-Electronics Package (`578.39M Toman` COGS):** Workshops operating multiple overhang setups (`L/D = 6, 8, 10`) purchase one detachable `STM32` FFT display box shared across 5 bars (keeping only the rigid sensor mount on each bar), reducing customer fleet capex by `~10–15%` while improving adoption.
* **Risk Warning on Conservative `8`-Unit SOM:** At `1,132.40M Toman`, selling only `8` units over 3 years yields `2,228.56M Toman` cumulative contribution — **`875.70M Toman` short of full NRE recovery**. Executing the BOM reductions below is mandatory to make the conservative `8`-unit floor break-even viable.

### 4.2 BOM Cost Reduction Roadmap (Targeting `~30–35%` COGS Reduction from `616.03M` to `~400M Toman`)
Because **`W-Ni-Fe` (`300.07M Toman` raw + `~87.0M Toman` import/duty/FX = `~62.8%` of COGS)** and **Industrial Electronics (`144.87M Toman` + `~42.0M Toman` import = `~30.3%` of COGS)** account for over **`93%` of unit COGS**, engineering cost-down must focus strictly on these two subsystems:

1. **`W-Ni-Fe` Core Optimization (`MAT-002`, Potential Savings: `135–190M Toman/unit` landed):**
   * **Near-Net-Shape Sintering (`-41M Toman` base + `-12M` import):** Eliminate purchasing `Ø42 × 140 mm` oversized raw stock (`3.491 kg`) and turning `0.505 kg` of expensive tungsten into scrap (`14.5%` material waste). Order precision-ground sintered cylinders (`Ø40.2 × 132.2 mm`, `~3.02 kg`) directly from powder metallurgy vendors.
   * **Batch-10+ Direct Powder/Sintering Procurement (`-105M Toman` base + `-30M` import):** Besharat's baseline assumes a conservative `2.25×` powder-to-certified-rod conversion factor (`$269.58/kg`). Securing direct batch-10 sintering quotes near the low-case benchmark (`~$170/kg`) cuts raw WHA cost by `~$350/unit`.
   * **Segmented / Step-Weighted Hybrid Core Option (FEA Trade Study):** Evaluate a `2.35–2.50 kg` shorter WHA insert (`Ø40 × 108 mm`, `μ_eff ≈ 0.25–0.27`) paired with high-density steel end caps vs full `2.986 kg` (`μ_eff = 0.319`); verify in Sims SLD sensitivity whether `-15%` mass ratio keeps `b_lim_safe >= 0.40 mm` while trimming `~60M Toman` landed cost.
2. **Electronics Architecture Localization (`ELEC-006..019`, Potential Savings: `85–110M Toman/unit` landed):**
   * **Industrialized Potted `ADXL1002` MEMS Module vs `$325` `IEPE 786A`:** Once Phase 1 PoC & Month 3–4 rear-flange SNR tests (`TEST-001`) verify that a potted `ADXL1002` (`$72` IC/carrier, `11 kHz` bandwidth, `25 µg/√Hz`) inside an `IP67` CNC housing delivers sufficient chatter SNR without the `$325` `Wilcoxon 786A` + `$24` `IEPE` constant-current source (`$349` raw = `~135M Toman` landed!), transitioning to ruggedized `ADXL1002` cuts electronics COGS by **`~95M Toman` per bar**.
3. **Combined Impact:** Implementing near-net sintered `W-Ni-Fe` batching + `ADXL1002` industrial packaging reduces Batch-10 COGS from **`616.03M` to `~395–430M Toman`**, lowering `30%`-margin selling price to **`~725–790M Toman`** (or maintaining `1,132M Toman` at `>50%` net margin where NRE breaks even in **`5–6` units**, making even the conservative `8`-unit SOM profitable!).

### 4.3 Mandatory Closure Plan for Open Placeholders (Quotes, Budgets & Interviews)
All brackets inside `Startup_Sharifi_Ph2/` remain intentionally unfabricated until the following concrete actions close them before the **Month 2 Purchase Gate**:

| Open Placeholder / Item | Owner | Specific Vendor / Action Required | Target Gate |
| :--- | :---: | :--- | :---: |
| **`MAT-002` `W-Ni-Fe` (`Ø40×132` / `Ø42×140`, `ASTM B777`)** | `COO` | Obtain dated proforma invoice from Chinese/domestic powder metallurgy supplier + confirm legal customs HS broker & OFAC clearance (`LOG-001`) | Month 1–2 |
| **`MAT-001` `AISI 4140` / `1.7225` (`Ø90 × 978 mm`)** | `COO` | Obtain written cut-bar quote with quench-and-temper certification from Shadabad / Isfahan (`fouladbonyan.com`) | Month 1 |
| **`MFG-003/004` Deep Gun-Drilling & Honing (`Ø48×190`, `Ø12`, `L=960`)** | `COO` | Secure 2 written shop proformas (`honing.ir`, `parsanat.com`) guaranteeing straightness (`Runout`) & `Ra <= 0.8 µm` | Month 2 |
| **`MECH-006/007` Custom `FKM/Viton` (`OD47×ID13×10`) & `MAT-003` `PDMS`** | `COO`/`CPO` | Get tooling mold + dynamic stiffness coupon quote (`samentejarat.com`) & `10,000 cSt` PDMS COA + viscosity-temp curve (`ravankarmahan.com`) | Month 2 |
| **`ELEC-005/006` Sensor Landed Quote (`ADXL1002` & `IEPE 786A`)** | `CTO`/`COO` | Obtain local electronics importer proforma (`STM32`, `ADC`, `IP67` connectors, `ADXL1002`/`786A`) | Month 2 |
| **`TEST-001..012` Lab Tariffs & UT In-Kind Appraisal** | `CTO`/`CEO` | Obtain official hourly tariff from UT `CAST` / Tarbiat Modares (`vibromodares.ir`) and signed non-cash lab equipment appraisal (`$9,470` / `2,838.16 MT` avoided Capex) | Month 2 |
| **RFB Row 6 (`9M` Marketing Split) & Fixed Y1–Y2 `OpEx`** | `COO`/`CMO` | Decide whether `41.63M Toman` demo/travel budget stays in Phase 3 or moves into 9-month RFB Row 6; finalize facility lease & admin payroll (`660 MT/yr` non-contract ref) | Month 2 |
| **`30–50` B2B Interviews (`INT-001..050`) & `A/B` Trial MOUs** | `CBDO`/`CMO` | Execute structured interviews (`Customer_Interviews/PLACEHOLDER_INTERVIEW_LOG.md`) starting with **Taknam Pasargad** & **Persian Machine Tool** to validate `TAM/SAM/SOM` counts, `WTP`, and `Ra`/ROI payback | Months 1–3 |
| **Native `SolidWorks` Set B CAD, `FEA` & `FTO` Clearance** | `CTO`/`CPO` | Draw native `.SLDPRT/.SLDASM` to frozen Set B (`960/320/640/Ø48/Ø40/2.986 kg`), add `Ø12 mm` pushrod (`MECH-014`), stepped centering sleeve (`0.75 mm` gap), insert pocket, run 3D `FEA`, and clear `US3447402A` / `KM4X63` FTO | Months 1–2 |
