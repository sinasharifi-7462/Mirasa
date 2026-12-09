# Mirasa (میراسا) — Comprehensive Startup Status, 100% Import Economics & Roadmap Report

**Document ID:** `RPT-MIRASA-STATUS-1405-09-12`  
**Financial & Curatorial Baseline:** `۱۴۰۵/۰۹/۱۲` (`2026-12-03`) + COO Review `۱۴۰۵/۰۹/۱۷` (`2026-12-08`) | Base Spot FX: `299,700 Toman/USD` (`SRC-061`)  
**Frozen Mechanical Baseline:** **Dimension Set B (`D = 80.0 mm`, `L_total = 960.0 mm`, `L/D = 8`)**  
**Prepared For:** Founding Team, Course Mentors (Prof. Aghil Yousefi-Koma, Eng. Mojarradi, Eng. Pourmand), and Seed Reviewers (UT Faculty of Engineering — CAST)

> [!IMPORTANT]
> **Radical Transparency Notice:** As of `۱۴۰۵/۰۹/۱۲`, **zero (`0`) physical prototypes** have been machined, **zero (`0`) written/stamped vendor proforma invoices** exist on file, and **zero (`0 / 50`) customer discovery interviews** have been logged. All unquoted hardware, market-count, and performance numbers are strictly segregated as either **verified catalog/simulation engineering targets** or **`[برآورد مهندسی / فرض پایه — نیازمند تایید میدانی]`**.

---

## 1. Exact Current Stage of Mirasa Across All Tracks

Mirasa is currently at **TRL 2–3 (Validated Analytical Concept / Pre-Prototyping)**: parametric mechanical sizing (`Set B`) and non-ideal dynamical simulations are synchronized across the repository, while native 3D CAD, hardware fabrication, vendor contracting, and industrial shop discovery remain open gates.

| Track / Workstream | Current Status | Completed Artifacts in `Startup_Sharifi_Ph2/` | Open Gaps & Blocking Gates |
| :--- | :--- | :--- | :--- |
| **Mechanical Geometry & CAD** | Frozen **Set B (`960.0 mm`)** specification & updated 2D schematics | `References/CAD/SAVD_Longitudinal_Section.jpg`, `SAVD_Transverse_Section_AA.jpg`, `README_CAD_SET_B.md` | Native parametric **`SolidWorks` (`.SLDPRT`/`.SLDASM`)** with full GD&T, 3D **FEA** (confirming cavity `Ø48.0×190.0 mm` local `-12.96%` `I` loss causes `< 5%` global stiffness drop), pushrod `MECH-014` (`Ø12.0 mm`) buckling check, and `MSC ADAMS` transient entry/exit shock analysis. |
| **Dynamical Simulations** | Updated to Set B (`m_d = 2.986 kg`, `m_1 = 4.85 kg`, `μ = 0.319`) & re-executed | `References/Simulations/{savd_model,path1..3}.py` + `6` PNG plots (`N_lobes = 80`, `300–1,200 RPM` gap-free) | Purely analytical (`Sims 2007` 2-DOF model + turret compliance `154.9 -> 140.0 Hz`, `±4%` FKM hysteresis, `20–60°C` PDMS viscosity sweep). Requires hardware FRF (`TEST-001`), FKM coupon compression (`TEST-002..004`), 8-hr shaker/thermal endurance (`TEST-005/006`), and A/B cutting (`TEST-008`). |
| **Financial & Supply-Chain Model** | Rebuilt under **`100.0%` Iran Import Burden** + **`1,260 / 1,638 MT` Y1/Y2 OpEx** + **12-Mo Y1 Cash Flow** (`0` formula errors) | `Financials/Financials.xlsx` (`8` live-formula sheets incl. `Y1_Monthly_CashFlow` + 3-level BEP) | Missing written vendor proformas (`Written_Supplier_Quotes/PLACEHOLDER_PENDING_QUOTES.md`) for `W-Ni-Fe` (`MAT-002`), deep honing (`MFG-003..012`), `PDMS 10,000 cSt` (`MAT-003`), custom `FKM` mold tooling (`MECH-006/007`), and sensors (`ELEC-005/006`); Row 6 `Marketing` (`0.00 MT`) + `5% RFB vs 20% COO` decision; signed lease/payroll backing `1,260 / 1,638 MT` OpEx. |
| **Market & Customer Discovery** | Bottom-up `Rentech` count & competitor landed umbrella modeled; field validation **unstarted** | `Market_Analysis/Market_Analysis_Mirasa_Ph2.{docx,pdf}` (`14` pp.), `References/Customer_Interviews/PLACEHOLDER_INTERVIEW_LOG.md` | **`0 / 50`** field interviews (`INT-001..050`) conducted. Conversion assumptions (`8–30` 3-yr SOM units), willingness-to-pay at `1,380–1,700 MT`, and distributor vs. direct-B2B buyer friction remain unvalidated. |
| **IP / FTO & Regulatory Compliance** | Key patent & dual-use flags identified; formal legal filing **unstarted** | Risk flags embedded in `Market_Analysis`, `RFB`, and `Supplier_RFQ_Requests.md` | No formal USPTO/EPO/Iran patentability & Freedom-to-Operate (**FTO**) opinion around **`US3447402A`** or **`Kennametal KM4X63`**; no customs broker opinion on **`OFAC` / dual-use `W-Ni-Fe` (`>90% W`)** importability. |
| **Course Deliverables (Phases 1–4)** | **Phase 1 RFP (`R2`) & Phase 2** synchronized; **Phase 3 Presentation Plan** added (`3min` & `6min`); **BP** not started | `RFB/RFB-SAVD-1405-02.{docx,pdf}`, `Market_Analysis_Mirasa_Ph2.{docx,pdf}`, `References/Startup_Navidi_Ph1_RFP_Mirasa_SAVD.{docx,pdf}`, `Pitch_Deck/Pitch_Deck_Mirasa_Ph2.{pptx,pdf}`, `Phase 3/Presentation_Plan/` | **Phase 3** (`Startup_Sharifi_Ph3.rar`: full Business Plan `BP`, Phase 3 Pitch Deck [`18 min / 36 min` or `15 min` English confirmation], and `10`-unit Pilot execution) is in preparation (`~20%` via Presentation Plan + `Y1_Monthly_CashFlow`). Note: `Phase 1/Deliverables/Startup_Navidi_Ph1.rar` & `Startup_Navidi_Ph1_Report.*` remain the original Nov 23 historical archive. |

### Frozen Hardware Baseline (Dimension Set B — Single Source of Truth)
* **Steel Body (`AISI 4140 / 1.7225`, `MAT-001`):** `D = 80.0 mm`, `L_total = 960.0 mm` (`Overhang = 640.0 mm` [`L/D = 8`] + `Clamping Shank = 320.0 mm` [`4D`]), cut from `Ø90 × 978 mm` raw bar (`48.84 kg`).
* **Internal Honed Bore:** `Ø48.0 × 190.0 mm` (`16.0 mm` wall thickness, surface finish `Ra <= 0.8 µm`, preserves `87.04%` local area moment of inertia `I`) + `Ø12.0 mm` rear axial passage.
* **Tungsten Heavy Alloy Core (`W-Ni-Fe`, `95W-3.5Ni-1.5Fe`, `ASTM B777`, `18.0 g/cm³`, `MAT-002`):** Finished `Ø40.0 × 132.0 mm` (**`m_d = 2.986 kg`** net) machined from `Ø42.0 × 140.0 mm` blank (`3.491 kg`).
* **Damping Fluid & Clearance:** **`121.35 mL`** of **`10,000 cSt`** PDMS silicone oil (`88%` fill of `137.90 mL` net annulus), **`0.75 mm`** active radial squeeze-film clearance controlled by stepped bore + central **`PTFE` sleeve (`Ø41.5 mm` ID, `MECH-008`)** (`SF >= 1.5`; `0.50 mm` max safe dynamic stroke vs. `79.36 µm` simulated RK4 stroke = **`9.45×` safety factor**).
* **Tunable Axial Preload & Sensing:** Rear **`M16 × 1.5`** screw (`0–6.0 mm` stroke, `4` turns) + **`51102`** axial thrust bearing + **`Ø12.0 mm` pushrod (`MECH-014`)** compressing dual **`FKM/Viton`** rings (`OD 47 / ID 13 / t = 10 mm`) to tune `130–210 Hz`; rear-flange **`IEPE 786A / ADXL1002` (`IP67`)** + **`STM32`** comb-filtered `FFT` operator guide.

---

## 2. Impact of the Realistic `100%` Iran Import & Black-Market Tariff Model

Replacing the prior underestimated `29%` nominal (`30.2%` CIF) import assumption with a realistic sanctioned-hardware landed model fundamentally alters Mirasa's unit cost structure, working-capital requirements, and go-to-market channel strategy.

### 2.1 Breakdown of the `100.0%` Landed Import Multiplier (`2.00×` FOB)
Applied uniformly across imported items (`W-Ni-Fe` billet `$1,001.25` FOB w/ 6% start factor + imported `IEPE 786A / STM32 / ADC / AFE / Display / Cable` `$475.00` FOB = **`$1,476.25` FOB/unit**) and benchmarked competitor tools:
1. **Multi-Hop Transit Freight & Insurance (`15.0%` FOB, min `$150/shipment`):** UAE / China / Turkey re-routing and consolidated air/sea insurance (`$221.44`).
2. **Customs Tariff, Commercial Benefit (`سود بازرگانی`), VAT & Red-Channel Clearance (`40.0%` CIF = `46.0%` FOB):** Effective border clearance burden on dual-use/precision industrial goods (`$679.07`).
3. **Parallel/Black-Market FX Spread & Multi-Hop Hawala/Sarrafi Settlement (`24.0%` FOB, `18%–25%` band):** Settlement spread above base spot (`299,700 Toman/USD`) plus UAE/China/Turkey re-invoicing markup (`$354.30`).
4. **Informal Broker & Dual-Use Compliance Risk Premium (`15.0%` FOB):** Grey-market intermediary clearing for high-density tungsten and restricted ICs (`$221.44`).
* **Total Landed Burden (`OPS-IMP`):** `15.0% + 46.0% + 24.0% + 15.0%` = **`100.0%` on FOB** (`$1,476.25` import surcharge + `$3.39` non-recoverable local tax = **`$1,479.64` = `443.45 MT`** per Batch-10 bar).

### 2.2 Recalculated Unit Economics, Capital Need & Market Sizing (`Financials.xlsx`)

| Financial Metric (`۱۴۰۵/۰۹/۱۲`, FX `299,700`) | Value (`MT` / Units) | USD Equivalent | Key Structural Insight |
| :--- | :--- | :--- | :--- |
| **Batch-10 Unit COGS (`D=80 mm`, Set B)** | **`924.84 MT`** | `$3,085.89` | **`47.8%` (`442.43 MT`) is pure import surcharge**; **`95.7%` (`884.86 MT`)** is tied to imported `WHA` + foreign electronics (`4.3% = ~40 MT` is local steel, machining, assembly). |
| **Variant COGS (`PoC` / `ENG` / `Single IND`)** | `653.90` / `772.91` / `938.95 MT` | `$2,181.84` / `$2,578.95` / `$3,132.95` | `1/5 Shared Electronics` variant lowers Batch-10 unit COGS to **`851.24 MT`**. (`Ø60 mm`: `573.83 MT`; `Ø100 mm`: `1,485.52 MT`). |
| **Recommended `30%` Channel List Price** | **`1,700.08 MT`** (`$5,672.60`) | Net Sales `1,343.06 MT` | Assumes `18%` distributor discount + `3%` warranty; Unit Contribution = **`418.22 MT`**; **Ph1+2 NRE BEP = `11` bars** (Month `26` in Base 24-unit SOM; conservative 8-unit SOM does **not** break even!). |
| **Direct-B2B `30%` Net Margin Price (`0%` Dist.)** | **`1,380.36 MT`** (`$4,605.81`) | Net Sales `1,338.95 MT` | Eliminating the `18%` distributor layer cuts customer price by `319.72 MT` (`-18.8%`) while preserving **`414.11 MT`** unit contribution (`BEP = 11` bars). |
| **Direct-B2B at `10%` Pilot Discount / Full List** | `1,530.07` / **`1,700.08 MT`** | Contrib `559.33` / **`724.23 MT`** | Selling direct at Full List (`42.6%` net margin) cuts NRE break-even to **`6` bars** (Month `18` / `22` total depending on cumulative schedule), achievable even inside the **`8`-bar SOM floor**. |
| **9-Month Development Cash (`5%` RFB / `20%` COO)** | **`3,684.83`** / **`4,210.99 MT`** | `$12,295` / `$14,051` | **`81.6%` (`3,006.75 MT`)** goes to Row 2 Special Materials/Imports (`1 PoC + 2 ENG + 1 IND`). Ph1 = `795.94` (`5%`) / `909.59 MT` (`20%`); Ph2 = `2,888.89` / `3,301.41 MT`. Economic NRE (incl. `98.74 MT` 35% team in-kind + `1.20 MT` MOQ) = **`4,328.27 MT`**. |
| **Phase 3 Pilot-10 Cash (`20%` COO) & 3-Ph Total** | **`11,438.28 MT`** / **`15,649.27 MT`** | `$38,166` / `$52,216` | Gate-7 contingent; 3-phase economic total = **`15,817.19 MT`**. |
| **Y1 & Y2 Fixed OpEx (Dec 8 COO Review)** | **`1,260.00 MT`** / **`1,638.00 MT`** | `$4,204` / `$5,465` | `105 MT/mo` Y1 (`55 MT` rent/ins + `50 MT` salaries/ops) + `+30%` Y2 growth (`[فرض عملیاتی — نیازمند قرارداد]`). Fixed-Cost BEP = **`4` bars/yr** (List/B2B) or **`2` bars/yr** (Direct List / Localized). |
| **Y1 Monthly Cash Flow & Liquidity Peak** | EBITDA **`+412.88 MT`** / Trough **`-1,011.62 MT`** | `$1,378` / `-$3,375` | Base (`4` bars, `40%` advance): M1 trough **`-1,011.62 MT`** (`-1,538.40 MT` Conservative; **`-3,854.71 MT`** if `0%` advance & M1 batch-4 import). Post-OpEx NRE recovery moves to **Y3** (`+681.59 MT` surplus) under List, or **Y2** under Direct List / Localization. |
| **Re-Priced Iran TAM / SAM / 3-Yr SOM** | List: `136–476B` / `68–238B` / `13.6–51.0B`<br>B2B: `110.4–386.5B` / `55.2–193.3B` / `11.0–41.4B` | Toman | `[برآورد مهندسی — نیازمند تایید میدانی]`: `Rentech` `80–140` / `40–70` / `8–15` firms (`1–2` bars each). |

### 2.3 Competitor Landed Price Umbrella & Why Localization Is Existential
Because imported European/US tooling faces the same `2.00×` (`+100%`) customs, parallel FX, and grey-broker barrier inside Iran:
* **Used `Sandvik Coromant 570-3C 60 808-40` (`Ø60 mm`, eBay `$3,499.99` FOB):** **`$6,999.98` = `2,097.89 MT`** street cost (`23.4%` **more expensive** than Mirasa's **brand-new `Ø80 mm`** `1,700.08 MT` List price, and **`52%` above** Direct-B2B `1,380.36 MT`).
* **New `Sandvik 570-3C 25 430 CR` (`Ø25 mm`, `$22,798.38` FOB):** **`13,665.35 MT`** landed (`8.04×` Mirasa List). Brand-new **`Ø80 mm`** (`Sandvik`/`Seco`/`KM4X63`) has no official Iran dealer (`[نیازمند استعلام کتبی]`, strictly `>> 2,098 MT`).
* **Small-Diameter Entry Competitors (`Ø25–32 mm` only, non-Ø80):** `MAQ AB STMD Ø25` = `688.11–769.63 MT`; `BIG DAISHOWA EWN/EWD Ø32` head = `630.73 MT`.

**Why Domestic Localization (`Import_Sensitivity`) Is Existential:**
Under `100%` baseline imports, **severe sanctions stress (`125%` burden)** pushes COGS to **`1,035.45 MT`**, collapsing `1,380.36 MT` B2B margin to **`22.0%`** (`BEP = 15` bars — dangerously close to the mid-SOM). Conversely, executing the two highest-leverage engineering cost-downs identified in `Import_Sensitivity` transforms Mirasa's resilience:
1. **Near-Net Sintered `W-Ni-Fe` (`3.02 kg` Batch-10, cutting billet waste & foreign machining from `$1,001.25` to `$544.90` FOB):** Drops Batch-10 COGS to **`651.31 MT`** (`-29.6%`, `49.8%` net margin @ `1,380 MT`, `BEP = 7`).
2. **In-House Potted Industrial `ADXL1002` Packaging (replacing `$325` FOB `IEPE 786A` + IEPE PSU with `$198` total foreign electronics FOB):** Drops COGS to **`758.81 MT`** (`-18.0%`, `42.0%` net margin, `BEP = 8`).
3. **Combined Near-Net `WHA` + Potted `ADXL1002` (keeping conservative `100%` tariff on remaining powder/ICs):** Slashes COGS **`-47.5%` to `485.28 MT` (`$1,619.20`)**, lifting Direct-B2B net margin at `1,380.36 MT` to **`61.8%`** and cutting Ph1+2 NRE break-even to **`6` bars** (profitable even below the `8`-unit SOM floor). Pairing that with direct China/Turkey sourcing (`65%` burden) yields **`407.35 MT` COGS (`67.5%` margin, `BEP = 5`)**.

---

## 3. Practical Workarounds While Shops, Customers & Vendor Proformas Are Inaccessible

Until field travel, workshop interviews, and signed supplier quotes are unlocked, the team should execute **five zero-access desk, academic, and surrogate validation tracks** while strictly flagging outputs as pre-field baselines:

1. **University Lab Bench Validation (`UT CAST` + Tarbiat Modares `vibromodares.ir`):**
   * Execute **steel-body + lead/brass surrogate absorber (`TEST-001..006`)** inside UT's Vibrations Lab using existing department assets (`PCB 086C03` modal hammer, 2 calibrated accelerometers, DAQ/oscilloscope, roughness/hardness/thermal bath = **`5,676.32 MT` avoided Capex @ `2.00×` replacement**). Because modal mass scaling (`μ`) depends only on absorber mass ratio and stiffness/damping tuning, a steel/brass lab surrogate validates: (a) **FKM coupon `k(θ)` & `25–35%` strain hysteresis (`TEST-002`)**, (b) **`PDMS 10,000 cSt` temperature sweep `20–60°C` & leak endurance (`TEST-003/005/006`)**, and (c) **rear-flange vs. tip FRF node coherence (`TEST-009`)**—de-risking >60% of physics **before ordering imported tungsten**.
2. **Public Tender, Procurement Portal & Customs Tariff Mining (Surrogate Demand + Price Proof):**
   * Mine published procurement tenders and vendor award notices on **`SetadIran`** (`ستاد الکترونیک دولت`), **MAPNA Group / TUGA**, **Machine Sazi Arak (`MSA`)**, **Esfahan Steel / Mobarakeh**, and **SADRA** portals to document actual heavy boring/turning tender volumes, insert consumption, and imported damped bar procurement tenders—creating auditable secondary proof of `SAM` demand without a single shop interview.
   * Verify **HS Codes** (8-digit Iranian Customs Book `کتاب مقررات صادرات و واردات` for sintered tungsten alloy bars `8101.99`, carbide boring tools `8207.70`, industrial accelerometers `9031.80`, PDMS `3910.00`) and official customs tariff + `سود بازرگانی` tiers via published Iranian customs schedules to replace the `40% CIF` engineering assumption with statutory HS-code citations.
3. **Structured Digital Micro-RFQs Using Existing Public Portal Templates (`Supplier_RFQ_Requests.md`):**
   * Send standardized, spec-frozen **Set B** RFQs (with anonymized 2D PDF drawings) to documented Iranian digital portals (`honing.ir`, `parsanat.com`, `samentejarat.com`, `ravankarmahan.com`, local PCB assemblers, and Shadabad steel stockholders) and Chinese sintered WHA manufacturers (`Alibaba` / Shenzhen/Zhuzhou tungsten powder metallurgy exporters) with a target UAE/Iran transit forwarder quote—converting `[برآورد مهندسی]` lines into dated PDF budgetary emails.
4. **Remote Technical Discovery via LinkedIn / Trade Directories & Machine-Tool Importers:**
   * Conduct 15-minute phone/online structured screening interviews with CNC programmers, tooling engineers, and purchasing managers at `Rentech`-listed plants (`تکنام پاسارگاد`, `ماشین‌ابزار پرشین`, `بهسازان جنوب`, `شیگان ره‌آورد`, `مپنا توگا`, `صدرا`) framed around *chatter frequency/L:D pain points and insert breakage rate* rather than price pitching, logging every refusal or non-response honestly in `Customer_Interviews/`.
5. **Decision-Gated Sensitivity Bounds in Phase 3 Business Planning:**
   * Present all unit economics as **three explicit decision gates** (`Bear 125% Tariff / Low SOM 8`, `Base 100% Tariff / 24 SOM`, `Localized Near-Net WHA + ADXL1002`), ensuring investors/jury clearly see that Phase 1 (`~796–910 MT`) buys down technical/supply risk *before* committing **`3,301 MT` Phase 2** or **`11,438 MT` Phase 3** capital.

---

## 4. Technical, Commercial, Legal & Academic Blind Spots Identified Across the Repo

An exhaustive cross-audit of `Phase 1/`, `Phase 2/`, `Meetings/Meeting_01_Summary.md`, `00_Guidelines & References/`, and `Startup_Sharifi_Ph2/` surfaced **9 critical blind spots** that must not be overlooked:

1. **Unmodeled Mechanical & Dynamic Risks (`L/D = 8`, Pushrod Buckling, Thermal Shift):**
   * **SolidWorks & FEA Missing:** `Ø48.0×190.0 mm` bore preserves `87.04%` local `I`, and a `Ø12.0 mm` axial hole runs through the `320.0 mm` shank; coupled with real chuck/turret overhang compliance (`f_1` can drop to `100–140 Hz`), the bar's true fundamental frequency could fall *below* the `130–210 Hz` absorber stroke.
   * **Slender Pushrod `MECH-014` (`Ø12.0 × >320 mm`) Buckling & Jamming:** Compressing stiff FKM rings (`~2.61×` stiffening under preload) through a `320+ mm` passage creates column buckling, thread galling (`M16×1.5`), and non-repeatable hysteresis (`±3.5%` already shown in `path3_operator_tuning_curve.png` requiring strict unidirectional tightening).
   * **2-Axis Orthogonal `X/Y` Cross-Coupling & Thermal Seal Failure:** Unsymmetrical turret compliance and cutting fluid ingress (`20–60°C` PDMS drop from `ζ = 0.292` to `0.177`, **Viton compression set** under static preload, and dynamic leakage through `MECH-015/016`) are unmodeled in 2-DOF `Sims 2007`.
2. **Patent Freedom-to-Operate (FTO) Blind Spot (`US3447402A` & `Kennametal KM4X63`):**
   * Mechanically preloaded elastomer damped boring bars (`M16` axial screw compressing dual elastomer rings around a heavy-metal mass in silicone fluid) sit directly in the prior-art shadow of **`US3447402A`**, `Sandvik Silent Tools`, and **`Kennametal KM4X63`**. Claiming novelty on the tuned damper alone is weak for Iran/international IP; Mirasa's defensible patent/trade-secret wedge lies specifically in the **flange-mounted comb-filtered FFT operator guidance paired with deterministic screw-turn tuning LUT**—requiring formal patent-attorney prior-art search (`OHD` in Phase 1/2).
3. **`OFAC` / Export-Control Dual-Use Risk on `W-Ni-Fe` (`95W-3.5Ni-1.5Fe`):**
   * Alloys exceeding `90%` tungsten (`ASTM B777` Class 3, `18.0 g/cm³`) trigger strict export-control / dual-use screening (`ECCN` / `OFAC` `SRC-059`). Relying on US quotes (`mts@tungsten.com`) is practically unexecutable; procurement **must** verify legitimate non-US powder metallurgy / near-net sintering routes via an experienced customs broker (`LOG-001`) **before** Phase 2 purchase orders.
4. **Signal Processing & Hardware Vulnerability of `IEPE` vs. `ADXL1002` at Rear Flange:**
   * A sensor mounted on the **rear flange** sits near a vibrational node / clamping boundary, attenuating tip chatter signal-to-noise ratio (`SNR`) while absorbing spindle gearbox harmonics (`1×..12×`). Transfer-function observability (`H_tip-to-flange`) is untested (`TEST-009`), and `IP67` protection against hot metal chips + pressurized neat/emulsion coolant needs live shop hardening.
5. **Financial Model Open Capital & Contract Gates (`۱۷ آذر` Review):**
   * `Financials.xlsx` now explicitly models Mohammad Besharat's reviewed **`1,260 MT` Y1 (`105 MT/mo`)** & **`1,638 MT` Y2 (`+30%`)** Fixed OpEx and the **12-Month Year-1 Monthly Cash Flow (`Y1_Monthly_CashFlow`)**; however, the underlying lease/payroll contracts remain unverified (`[فرض عملیاتی — نیازمند قرارداد]`), **custom `FKM` mold tooling (`MECH-006/007`)** is still unquoted (`0.00`), **`Row 6` 9-month Marketing** remains `0.00 MT` (`41.63 MT` only in Phase 3), and the team must formally lock **one contingency standard (`5% RFB: 3,684.83 MT` vs. `20% COO: 4,210.99 MT`)** across `RFB`, `BP`, and CEO slides.
6. **Working Capital Trap (`Phase 3` `11,438 MT` + Y1 `1,012–3,855 MT` Cash Trough):**
   * Financing a 10-bar pilot batch under `100%` upfront import cash + `4–12` week tungsten/sensor transit creates a **`11,438 MT` Phase 3 cash sink**, and Year-1 operations create a **`-1,011.62 MT` to `-3,854.71 MT`** monthly trough depending on customer advance terms—requiring deposit milestones (`40–50%` customer PO advance) or Innovation & Prosperity Fund (`صندوق نوآوری و شکوفایی`) debt/grant bridge.
7. **Unverified Market Counts & `0 / 50` Customer Interviews:**
   * Existing `Rentech` (`561` shops -> `80–140` TAM / `40–70` SAM) counts lack direct field verification of how many shops actually turn `L/D >= 6` at `D = 80 mm` (vs. `D = 40–60 mm`) and whether operators trust/use manual wrench tuning on shift changes.
8. **UT `Pamphlet.pdf` Compliance & Visual Quality Audit Gap:**
   * While `Market_Analysis`, `RFB`, `RFP`, and `Pitch_Deck` inside `Startup_Sharifi_Ph2/` follow academic structure, full compliance checks against `00_Guidelines & References/UT_ENGINEERING_PAMPHLET_GUIDELINES.md` (strict `2.5 cm` margins, zero English mixed-font drift inside Persian tables, Booktabs spacing, pure B Nazanin + TNR typography across every caption and figure) should be re-verified when converting deliverables into **Phase 3 Business Plan (`Startup_Sharifi_Ph3.rar`)**.
9. **Phase 3 Readiness & Jury Defense Alignment (`Meetings/Meeting_01_Summary.md`, `Phase 3/Presentation_Plan/` & `Phase 3/README.md`):**
   * **50%** of Phase 3 jury weight comes from external investors/evaluators (`Mojarradi` / `Aref Nazari`). On `۱۴۰۵/۰۹/۱۷`, Mohammad Besharat delivered `Phase 3/Presentation_Plan/Mirasa_Presentation_{3min,6min}_Per_Member.pdf` defining the 6-member narrative (`CPO -> CTO -> CMO -> CBDO -> COO -> CEO`), prep matrices (`نیاز مشتری/ویژگی/سنجش`, `شاهد موجود و آزمون بعدی`, `GTM`, `مسیر فروش`, `جدول ماهانه ۱۲ماهه`, `سرمایه/مصرف/خروجی`), supporting slides, and role splits (`Amirali`: file integration; `Tahmineh`: visual coordination; `Mohammad + Sina`: numerical reconciliation). Still open: confirming **Persian (`18 / 36 min`) vs. English (`15 min`)** format with Prof. Yousefi-Koma and writing the full **`BP` (`Startup_Sharifi_Ph3.rar`)**.

---

## 5. Prioritized Step-by-Step Execution Checklist (Next 30 / 60 / 90 Days)

*(All assignments reference official UT team members, student IDs, and `@ut.ac.ir` emails strictly—no external social handles.)*

### Founding Team Roster Reference
| Name | UT Student ID | Role | University Email | Core Ownership |
| :--- | :--- | :--- | :--- | :--- |
| **Sina Sharifi (سینا شریفی)** | `810603264` | **CEO** (Team Lead) | `sharifi.s@ut.ac.ir` | Jury defense, UT/CAST lab MOUs, seed investors, `RFB`/grant orchestration |
| **Amirali Navidi (امیرعلی نویدی)** | `810603319` | **CTO** | `navidi.amirali@ut.ac.ir` | Native `SolidWorks` Set B, `FEA`/`ADAMS`, `STM32` FFT firmware, `TEST-001/009` |
| **Mohammad Besharat (محمد بشارت)** | `810602279` | **COO** | `besharat.m@ut.ac.ir` | Vendor proformas (`MAT/MFG/ELEC`), customs `HS` verification, `Financials.xlsx`, Phase 3 BP monthly cash flow |
| **Saghi Asadi (ساقی اسدی)** | `810603211` | **CPO** | `asadi.s@ut.ac.ir` | `FKM`/`PDMS` coupon test protocols (`TEST-002..006`), `FTO`/patent brief, `UT Pamphlet` QA |
| **Tahmineh Abouei (تهمینه ابویی)** | `810603204` | **CMO** | `abouei.t@ut.ac.ir` | Customer interviews (`INT-001..050`), English Phase 3 deck/brochure, demo collateral |
| **Anahita Kakavand (آناهیتا کاکاوند)** | `810603291` | **CBDO** | `kakavand.a@ut.ac.ir` | Tender/archive mining, competitor `Ø80` import quotes, pilot LOIs (`Teknam`/`Persian`/`MAPNA`) |

### Phase Gate 1 — Days 1–30: De-Risk CAD, Customs Reality & Zero-Cost Validation
1. **[CTO — Amirali Navidi]:** Build complete parametric **`SolidWorks` Set B assembly** (`D=80.0 / L=960.0 / Ø48×190 / Ø40×132 / Ø12 pushrod / PTFE sleeve`) with full `GD&T`, run **3D FEA modal + pushrod buckling + local `I` check** and **`MSC ADAMS` 2-axis cutting entry/exit shock**. **Done =** FEA confirms `< 5%` global stiffness loss and buckling `SF >= 2.0`.
2. **[CPO — Saghi Asadi & CTO]:** Submit formal UT `CAST` / Tarbiat Modares lab booking & coupon test protocol for **FKM shore-A / compression set (`TEST-002`)** and **`PDMS 1,000 / 5,000 / 10,000 cSt` `20–60°C` viscosity + leak check (`TEST-003/005`)** using a steel/brass PoC mass before tungsten purchase. **Done =** Dated lab reservation + bench test matrix.
3. **[COO — Mohammad Besharat]:** Issue frozen Set B anonymized RFQ pack (`Supplier_RFQ_Requests.md`) to Shadabad `AISI 4140` stockholders, `honing.ir` (`Ø48×190` + `Ø12×960` runout guarantee), `samentejarat.com` (`FKM` mold), `ravankarmahan.com` (`PDMS`), Chinese near-net sintered `W-Ni-Fe` suppliers, and **1 licensed Iranian customs broker (`HS` codes + `OFAC` screening)**. **Done =** >= 5 written/PDF budgetary proformas & verified landed tariff rate logged in `Written_Supplier_Quotes/`.
4. **[CBDO — Anahita Kakavand & CMO — Tahmineh Abouei]:** Mine public **`SetadIran` / MAPNA / Arak / Mobarakeh** heavy-turning procurement tenders AND obtain **1 written Iranian importer quote** for a brand-new `Ø80 mm` damped boring bar (`Sandvik`/`Seco`/`KM4X63`) + execute first **15 remote CNC engineering screening calls**. **Done =** 15 logged calls in `Customer_Interviews/` + tender/competitor evidence dossier.
5. **[CEO — Sina Sharifi & CPO]:** Commission an FTO & prior-art memo comparing Mirasa's rear-flange `FFT + manual screw LUT` against `US3447402A` and `Kennametal KM4X63`, and initiate `Startup_Sharifi_Ph3` outline (`Business Plan` + English jury deck). **Done =** Written FTO summary + Phase 3 skeleton approved by Prof. Yousefi-Koma / TAs.

### Phase Gate 2 — Days 31–60: Lab Bench Proof, Electronics Cost-Down & Phase 3 Submission Readiness
1. **[CTO & CPO]:** Build & test **1 steel/brass PoC absorber bar (`TEST-001` Impact Hammer `FRF` tip & rear flange)** in UT `CAST` lab; verify actual turret/fixture `f_1` (`130–210 Hz` band coverage), `H_tip/H_flange` SNR, and unidirectional preload repeatability (`4` turns). **Done =** Measured lab FRF peak reduction `>= 60%` matching calibrated `savd_model.py` within `±10%`.
2. **[CTO & COO]:** Bench-prototype the **potted `ADXL1002 + STM32` industrial sensor module (`$198` FOB)** vs. `IEPE 786A` (`$325` FOB) in oil/coolant immersion (`IP67`) + comb-filtered `FFT` bench test. **Done =** Proven `ADXL1002` SNR sufficiency locking in **`166 MT/bar`** COGS savings.
3. **[COO & CEO]:** Finalize **contingency selection (`5% RFB` vs. `20% COO`)**, inject Day-30 **`FKM` custom mold tooling** & **9-month Marketing Row 6** quotes into `Financials.xlsx`, lock signed lease/payroll backing the **`1,260 / 1,638 MT`** Y1/Y2 Fixed OpEx, extend `Y1_Monthly_CashFlow` into the Phase 3 **`Business Plan` (`Startup_Sharifi_Ph3`)**, and draft the **Direct-B2B + Near-Net Localization (`485.28 MT` COGS)** pricing offer. **Done =** Zero-conflict `Business Plan` + `RFB` + `Slide 23` reconciliation.
4. **[CMO & CBDO]:** Complete **`30–50` target discovery logs**, secure **2 signed non-binding A/B cutting trial LOIs** (e.g., `تکنام پاسارگاد`, `ماشین‌ابزار پرشین`), and rehearse the **15-minute English Phase 3 defense**. **Done =** Ready-to-deliver `Startup_Sharifi_Ph3.rar` complying with `UT_ENGINEERING_PAMPHLET_GUIDELINES.md`.

### Phase Gate 3 — Days 61–90: Near-Net Tungsten Procurement, Workshop A/B Cutting & Seed Tranche
1. **[COO & CTO]:** Pass Month-2/3 procurement gate -> order **Near-Net sintered `W-Ni-Fe` (`Ø40.2×132.2 mm`, `18.0 g/cm³`)**, hone `AISI 4140` Set B body, assemble **Engineering Prototypes (`2` units) + Industrial Shielded Prototype (`1` unit)**, and run **8-hr shaker + thermal cycling (`TEST-005/006`)**. **Done =** Zero oil leakage & zero FKM permanent-set drift out of spec.
2. **[CTO, CPO & CBDO]:** Execute matched **A/B workshop cutting trials (`TEST-008`)** at an industrial CNC lathe (`L/D = 8`, `300–1,200 RPM`, `CNMG120408`) comparing standard bar vs. Mirasa SAVD with profilometer (`Ra` target `~1.0–1.6 µm` vs. chatter) and real operator screw-turn usability audit. **Done =** Signed field trial report & measured ROI payback sheet.
3. **[CEO & Whole Team]:** Deliver **15-minute English Phase 3 defense** backed by live FRF/A-B hardware data + verified vendor proformas + signed trial LOIs, and negotiate **Tranche-based Seed / Innovation & Prosperity Fund financing** (`Phase 2 -> Phase 3 Pilot-10` with `>= 40%` customer advance payment terms to neutralize working-capital peaks).
