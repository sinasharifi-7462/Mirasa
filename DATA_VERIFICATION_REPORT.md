# Mirasa (میراسا) — Comprehensive Technical, Financial & Deliverable QA Audit Report

* **Project:** Mirasa (میراسا) — Smart Tunable Vibration-Damped Boring/Turning Bar (`SAVD`: Mechanically Tunable Passive Dynamic Vibration Absorber with FFT Sensor Guidance)
* **Institution & Course:** Mechanical Vibrations (`نیم‌سال اول تحصیلی ۱۴۰۶–۱۴۰۵`) — University of Tehran, School of Mechanical Engineering (`CAST`)
* **Monetary & Audit Base Date:** `۱۴۰۵/۰۹/۱۲` (`FX = 299,700 Toman/USD`; Unified Currency: `میلیون تومان (MT)`)
* **Scope Audited:** `Mirasa_Guidelines.md`, `00_Guidelines & References/`, `Phase 1/`, `Phase 2/` (`Ph2_TechnicalComparison-Assumptions.{md,docx,pdf}`, `Cost_Research/`, `Archive/Market_Analysis_Drafts/`, `CAD/`, `Simulations/`), and rebuilt package `Startup_Sharifi_Ph2/` (`Financials/`, `Market_Analysis/`, `RFB/`, `References/`).
* **Isolation & Legacy Scope:** Existing repository folders (`00_Guidelines & References/`, `Meetings/`, `Shared Assets/`, `Phase 1/`, `Phase 2/`, `Phase 3/`, `Phase 4/`) were kept **read-only**. Pre-existing `Startup_Sharifi_Ph2/Pitch_Deck/` (`Pitch_Deck_Mirasa_Ph2.{pptx,pdf}` from commit `e67a1a8`) was **intentionally left untouched/deferred** per explicit team instruction.

---

## 1. Executive QA Verdict & Readiness Scorecard

| Audit Gate | Verdict Badge | Rationale & Gate Conditions |
| :--- | :--- | :--- |
| **Course / Phase 2 Deliverable Package (`Startup_Sharifi_Ph2/`)** | **`[CONDITIONAL GO]`** | Mathematical reconciliation (`Financials.xlsx`), UT `Pamphlet.pdf` typography/A4 compliance, strict separation of facts vs. assumptions, retirement of Phase 1 active PZT errors, and integration of CPO (`Ph2_TechnicalComparison-Assumptions`) + COO (`Cost_Research`) + CMO/CBDO reports are complete in `Market_Analysis/`, `RFB/`, `Financials/`, and `References/`. Conditions remaining open: legacy `Pitch_Deck/` deferred for later sync, plus unresolved physical/vendor placeholders below. |
| **External Investor Funding & Commercialization Gate** | **`[NO-GO]`** | **Hard-blocked prior to Month 2–3 Stage-Gate** by: (a) `0` written supplier proformas (`Written_Supplier_Quotes/`), (b) `0` executed B2B shop interviews (`Customer_Interviews/`), (c) `0` physical `FRF`/coupon/shaker/`A/B` cutting tests, and (d) critical unresolved CAD/FEA geometry conflicts (`900/Ø46/Ø38` vs. `960/Ø48/Ø40`, missing `Ø12 mm` pushrod `MECH-014`, `2.61×` Viton strain limit, `L/D=8` baseline frequency `≤ 129 Hz`). |

### Repository & Deliverable QA Scorecard

| Category | Scope / Count Tracked | Current Status Badge |
| :--- | :--- | :--- |
| Reconciled Financial Engine (`Financials.xlsx`) | 6 worksheets, live Excel formulas, `0` formula errors (`FX = 299,700`, `۱۴۰۵/۰۹/۱۲`) | **`[VERIFIED / CORRECT]`** |
| Rebuilt Phase 2 Narrative Package (`Market_Analysis/`, `RFB/`, `References/`) | UT A4 `2.5 cm` margins, `B Nazanin`/`TNR` monochrome, 7-col Team Table, updated Ph1 RFP | **`[VERIFIED / CORRECT]`** |
| Engineering & Validation Evidence (`Written Quotes`, `Interviews`, `Lab Tests`, `CAD/FEA`, `Fixed OpEx`, `9M Mktg Split`) | `6` mandatory verification workstreams + `Pitch_Deck/` deferred | **`[MISSING / INCOMPLETE]`** |
| Retired Legacy Errors (`110M`, `150–200M`, `$1,200`, `10,000 Stokes`, `19.3 g/cm³`, `TR-TUGA-VIB-1403`, `L/D ≤ 6`, `Synthetic Ra`, `Blank SLD 300–695`) | `12+` invalid claims, unit errors, broken URLs & UT rule violations quarantined/fixed | **`[INCORRECT / INVALID]`** |
| Cross-Document Divergences (`Geometry`, `Radial Gap`, `PDMS Volume`, `Taxonomy`, `ζ & m_eq`, `Frequency Range`, `TAM/SAM/SOM`, `Horizon/Date`, `SHA-256`) | `9` structural contradictions audited; commercial/financial items reconciled, hardware blockers flagged | **`[DATA CONFLICTS & CONTRADICTIONS]`** |

---

## 2. Deep-Dive Critique of `Phase 2/Ph2_TechnicalComparison-Assumptions.{md,docx,pdf}`

* **Author & Provenance:** Saghi Asadi (`CPO`), merged at commit `9e5cb32` (`Added Saghi's Market Analysis`).

### 2.1 Technically Sound Contributions (`[VERIFIED / CORRECT]`)
1. **Accurate Theoretical Taxonomy (`Den Hartog` + `Sims`):** Correctly distinguishes Mirasa from active/semi-active systems as a **Mechanically Tunable Passive Dynamic Vibration Absorber with Sensor Guidance** (`جاذب غیرفعال قابل تنظیم با راهنمای حسگر`), anchored in equal-peak $|H(\omega)|$ tuning (Den Hartog [9]) and $\text{Re}[G(\omega)]$ receptance minimization (Sims [3]).
2. **FFT Harmonic Discrimination Physics:** Correctly identifies that chatter frequency $f_c$ sits above structural $f_n$ due to regenerative phase delay and requires filtering spindle/gearbox harmonics rather than naive spectral maximum (`argmax`) detection.
3. **Eight Quantitative Mechanical Risk Identifications:**
   * **`2.61×` Viton Stiffness Ratio (`(210/130)²`):** Demonstrates that spanning `130–210 Hz` requires increasing lateral stiffness from `1.67` to `4.35 MN/m`, inducing `25–35%` compression strain across two Viton O-rings across a `6 mm` preload stroke (`Compression Set` and lock-up risk).
   * **Euler-Bernoulli Cantilever Check (`D = 80 mm`, bore `Ø48–52 mm`):** Shows ideal clamped-free first mode drops to `~163 Hz` at `L/D = 7`, `~129 Hz` at `L/D = 8` (`100–120 Hz` with realistic turret compliance — below the `130 Hz` lower target!), and `< 90 Hz` at `L/D = 10`, with `11–13%` local $I_{\min}$ stiffness loss from boring the internal cavity.
   * **Effective Modal Mass (`m_eq ≈ 0.2427 · m_overhang`):** Quantifies overhang modal mass at `3.5–4.9 kg` (`μ ≈ 0.5–0.7` for boring) and warns that Turning flexible workpieces decouples damper effectiveness relative to Boring.
   * **Operational Failure Modes:** Identifies viscoelastic hysteresis (necessitating unidirectional tightening-only SOP), `M16×1.5` vibration loosening, rear-flange nodal attenuation/SNR risk, `X/Y` turret cross-coupling, and `8-hour` shaker/thermal viscosity drift + seal leakage hazards.

### 2.2 Unvalidated Assumptions (`[MISSING / INCOMPLETE]`)
* All stiffness/frequency shifts (`1.67 → 4.35 MN/m`, `130–210 Hz`), `PDMS` optimal viscosity (`1,000 / 5,000 / 10,000 cSt`), thermal frequency drift, `X/Y` cross-coupling magnitude, and rear-flange SNR remain **analytical estimates with zero physical test curves, FEA stress outputs, or FFT code verification**.

### 2.3 Errors, Omissions & Contradictions in `Ph2_TechnicalComparison-Assumptions`
1. **`[INCORRECT]` Repeats Invalid Commercial Pricing:** Table rows 1 and 2 repeat Tahmineh Abouei's unverified **`110M Toman`** price for Mirasa and **`150–200M Toman`** for imported Sandvik/Seco bars — directly contradicting Mohammad Besharat's `Financials.xlsx` (`COGS = 616.03 MT`; modeled price `984.07–1,621.12 MT`; observed Sandvik Ø25 CR `$22,798.38`). Reconciled cleanly in `Startup_Sharifi_Ph2/Market_Analysis/`.
2. **`[INCORRECT]` Omits Critical Tunable Benchmark Competitors:** Excludes **`Kennametal KM4X63 Tunable Bars`** (critical prior art proving workshop tunability already exists commercially and triggering FTO review alongside `US3447402A`), plus **`Mitsubishi Dimple Bar`** and **`Walter Accure·tec`** from `Cost_Research/`.
3. **`[INCORRECT]` Misattribution of the `10,000 Stokes` Error:** Blames Anahita Kakavand (`CBDO`) for the `10,000 Stokes` viscosity unit typo, whereas primary file inspection confirms it appeared in Tahmineh Abouei's (`CMO`) `فاز دوم.md/.docx` (`ph2.md` by Anahita did not contain `Stokes`).
4. **`[CONFLICT]` Unreconciled Bore/Length Assumption:** Assumes `Ø48–52 mm` cavity (`Cost_Research` uses `Ø48`, `960 mm`, `2.986 kg`) without flagging the conflict against `Mirasa_Guidelines.md` and `CAD/` (`Ø46`, `900 mm`, `2.5 kg`).
5. **`[INCORRECT]` UT Formatting Violation:** Formatted on **US Letter (`21.59 × 27.94 cm`)** with **`2.54 cm` margins** rather than UT `Pamphlet.pdf` mandatory **A4 (`21.0 × 29.7 cm`)** and **`2.5 cm` margins**.

---

## 3. Section A — `[VERIFIED / CORRECT]`

1. **COO Financial Engine & Formula-Driven `Startup_Sharifi_Ph2/Financials/Financials.xlsx`:**
   * Derived strictly from `Phase 2/Cost_Research/Deliverables/` (`Anti_Vibration_Bar_Iran_Cost_Analysis.xlsx` & `بودجه ساده سه فاز.xlsx`) at `FX = 299,700 Toman/USD`, base date **`۱۴۰۵/۰۹/۱۲`**, Excel COM recalculated with **`0` formula errors**.
   * **Unit COGS:** Batch-10 Industrial Bar = **`$2,055.47` (`616.03 MT`)**; Single Industrial Unit = **`$2,102.53` (`630.13 MT`)**; Shared 1/5 Electronics Module Option = **`578.39 MT`**.
   * **Modeled Selling Prices (`18%` Channel Discount + `3%` Warranty):** `984.07 MT` (`20%` net margin, `BEP = 20` units), **`1,132.40 MT` (`30%` recommended base, `BEP = 12` units)**, `1,333.39 MT` (`40%`, `BEP = 8` units), `1,621.12 MT` (`50%`, `BEP = 5` units).
   * **9-Month Development Capital (`9Month_Allocation` = RFB Table 1):** Direct Cash Subtotal = **`2,489.35 MT`** (`R&D = 82.26`, `Materials/Elastomers/Sensors = 1,986.74`, `Machining = 133.12`, `Personnel 9-mo = 183.36`, `Lab/Pilot Tests = 103.87`, `Marketing/Sales = 0.00 [نیازمند نهایی‌سازی]`); Total Cash with **`5%` RFB Contingency (`124.47 MT`) = `2,613.81 MT`** vs. Total Cash with **`20%` COO Contingency (`497.63 MT`) = `2,986.98 MT`** (`3,104.26 MT` Economic Budget including `98.74 MT` team `35%` in-kind contribution and `1.20 MT` MOQ reserve); Phase 3 Pilot-10 Cash = **`7,732.47 MT`** (3-Phase Total Cash = **`10,719.44 MT`**).
   * **Re-Priced Market Bounds (`1,132.40 MT`):** `TAM = 90.6–317.1B Toman` (`80–280` tools), `SAM = 45.3–158.5B Toman` (`40–140` tools), `SOM (3-yr) = 9.1–34.0B Toman` (`8–30` tools; Base Scenario `24` units reaches cumulative `NRE` recovery at Month `27` / `18` months post-development; Conservative `8` units fails full `NRE` recovery without BOM/margin adjustment).
2. **Verified Market & Competitor Facts:**
   * Observed competitor pricing (`Sandvik 570-3C 25 430 CR` new = `$22,798.38`, `570-3C 60 808-40` used eBay = `$3,499.99`, `MAQ STMD` small-bar base = `$1,148–$1,284`, `BIG DAISHOWA` modular base = `169,800 JPY`), plus `Kennametal KM4X63`, `Mitsubishi Dimple Bar C009B`, and `Walter Accure·tec`.
   * Macro surveys (`Deloitte 2026`, `PwC 2026`), `Rentech Digital` directory benchmark (`561` shops), and `6` verified public Iranian industrial targets (`تکنام پاسارگاد`, `ماشین‌ابزار پرشین`, `بهسازان جنوب`, `شیگان ره‌آورد`, `مپنا توگا`, `صدرا`).
3. **Compliant Deliverable Suite in `Startup_Sharifi_Ph2/`:**
   * `Market_Analysis/Market_Analysis_Mirasa_Ph2.{docx,pdf}`, `RFB/RFB-SAVD-1405-02.{docx,pdf}`, and `References/Startup_Navidi_Ph1_RFP_Mirasa_SAVD.{docx,pdf}` rebuilt on UT A4 `2.5 cm` margins, monochrome `B Nazanin`/`Times New Roman`, Booktabs 3-line tables with titles above, `بسمه تعالی` strictly off outer cover (`Pamphlet Rule 14`), unified 6-member 7-column team table (`تهمینه ابویی`, `abouei.t@ut.ac.ir`, BOM owned by `محمد بشارت`), and zero fabricated `TR-TUGA-VIB-1403` / Phase 1 PZT leftovers.

---

## 4. Section B — `[MISSING / INCOMPLETE]`

All unverified values below were intentionally kept empty with bracketed placeholders inside `Startup_Sharifi_Ph2/` under the strict anti-fabrication rule:

1. **Written Supplier Proforma Invoices (`0` on file):** Quantified in `References/Written_Supplier_Quotes/PLACEHOLDER_PENDING_QUOTES.md` for `MAT-002` (`W-Ni-Fe` sintered rod + OFAC/customs routing), `MAT-001` (`AISI 4140`), `MCH` (deep gun-drilling `L=900 mm` & honing `Ø46/Ø48`), `ELEC` (`IEPE 786A`, `STM32`, `IP67`), `FKM` mold/`PDMS 10,000 cSt`, and `CAST` lab hourly rates — all tagged `[مبلغ: نیازمند استعلام کتبی]`.
2. **Customer Discovery Interviews (`0` executed):** Tracked in `References/Customer_Interviews/PLACEHOLDER_INTERVIEW_LOG.md` (`30–50` planned interviews; `INT-001..050` empty). All Rentech-derived `TAM/SAM/SOM` conversion rates, shop payback times, and funnel conversion metrics (`40%` target) carry `[نتیجه مصاحبه میدانی: در حال انجام]` or `[فرض پژوهش — نیازمند تایید میدانی]`.
3. **Physical Testing & Lab Validation (`0` prototypes built):** Missing `PoC` build, modal hammer `FRF` (`0.5 mm` pitch sweep), FKM `25–35%` compression coupon test, 3-grade `PDMS` (`1,000/5,000/10,000 cSt`) free-decay test, `8-hr` shaker + thermal + seal leakage tests, 2-axis `X/Y` turret `FRF`, and shop `A/B` cutting trials with profilometer `Ra` (`TEST-001..012`).
4. **Engineering Models Missing / Incomplete (`References/Engineering_Validation_Status.md`):** Native `SolidWorks` parametric CAD assembly (`MECH-014` `Ø12 mm` pushrod + insert pocket + radial gap sleeve missing), 3D `FEA` stress/modal check, `ADAMS` MBD simulation, real `FFT` spindle-harmonic filter code, fixed `N_lobes >= 50` SLD code, and `FTO` patent clearance report (`US3447402A`, `KM4X63`).
5. **Unfinalized Budget & Valuation Line Items in `Financials.xlsx` & `RFB`:**
   * Row 6 `Marketing/Sales (9-Mo)` = `0.00` (`[مبلغ: نیازمند نهایی‌سازی بودجه ۹ ماهه]`, as Besharat pushed `41.63 MT` demo costs into Phase 3).
   * Fixed Y1–Y2 `OpEx` (facility rent `660 MT/yr` non-contract reference, admin payroll) = `[مبلغ: نیازمند تعیین]`.
   * University of Tehran `CAST` Lab non-cash appraisal (`$9,470` / `2,838.16 MT` avoided Capex) = `[مبلغ: نیازمند ارزش‌گذاری آزمایشگاه دانشگاه]`.
6. **Deferred Pitch Deck (`Startup_Sharifi_Ph2/Pitch_Deck/`):** Existing `Pitch_Deck_Mirasa_Ph2.{pptx,pdf}` (from commit `e67a1a8`) was **left untouched/deferred per explicit user instruction** (*"Skip Pitch Deck Completely"* / *"leave it be for now"*) and remains out of sync until the dedicated Pitch Deck phase.

---

## 5. Section C — `[INCORRECT / INVALID]`

| Artifact / Source | Flawed Claim / Defect Identified | Engineering / QA Impact & Remediation in `Startup_Sharifi_Ph2/` |
| :--- | :--- | :--- |
| `Phase 2/Archive/.../فاز دوم.md` & `Ph2_TechnicalComparison` | **`110M Toman`** selling price & **`150–200M Toman`** Sandvik import estimate; unsourced **`2,500 / 875 / 12–85`** counts | Economically impossible (`110 MT` is `5.6×` below `616.03 MT` batch-10 COGS). Replaced across `Market_Analysis` and `RFB` with `Financials.xlsx` (`984.07–1,621.12 MT`) and `Rentech` `80–140 / 40–70 / 8–15` + `[فرض پژوهش]`. |
| `Phase 2/Archive/.../ph2.md` | **`$1,200`** invalid selling price; broken `.html.html` URL (`line 744`); `§7-10` centrifugal slip on stationary bar | Purged `$1,200`; fixed URL; removed rotating centrifugal slip claim (SAVD is stationary on turret). |
| `فاز دوم.md` & `Mirasa_Guidelines.md` | **`۱۰٬۰۰۰ استوکس` (`Stokes`)** viscosity typo & **`L/D ≤ ۶`** inverted ICP inequality | `10,000 St = 1 m²/s` (`100×` error vs. `10,000 cSt = 0.01 m²/s`). Fixed to `10,000 cSt` and `L/D ≥ 6`. |
| `Mirasa_Guidelines.md` | **`~19.3 g/cm³`** density attributed to `W-Ni-Fe` | `19.3 g/cm³` is pure tungsten (unmachinable brittle). Actual `95W-3.5Ni-1.5Fe` (`ASTM B777`) is `18.0 g/cm³` (`2.49 kg` for `Ø38×122 mm`). Corrected in all rebuilt Phase 2 docs. |
| `Phase 2/CAD/*.jpg` | Physically disconnected `M16×1.5` piston behind solid steel wall (zero `Ø12 mm` pushrod) | Documented as a **Critical Design Blocker** in `Engineering_Validation_Status.md`, `Market_Analysis` Table 1-3, and `RFB` Risk Matrix. |
| `Phase 2/Simulations/*.py` | `m1 = 21.0 kg` artificial modal mass; blank **`300–695 RPM`** SLD (`N_lobes = 14`); synthetic linear `Ra = k·RMS`; bar-chart `FFT` | Flagged strictly as **Analytical Targets**, prohibited from performance guarantees, and scheduled for `N_lobes >= 50` and scallop `Ra` fixes in WP-1. |
| `Phase 1` Raw Drafts (`*.tex`) | Fabricated references (`Ref01–Ref04`, **`TR-TUGA-VIB-1403`**), PZT/FPGA/Wire-EDM scope, `1,350M Toman` note | Stripped completely from `Startup_Navidi_Ph1_RFP_Mirasa_SAVD.{docx,pdf}`, `Market_Analysis`, and `RFB`. |
| Raw Draft Formatting (`فاز دوم`, `ph2`, `Ph2_TechnicalComparison`) | `به نام خدا` on outer cover (`فاز دوم`), US Letter page size (`Ph2_TechnicalComparison`), misspelled `تیمنه` / `tahmineh.abouei@ut.ac.ir` | Enforced UT `Pamphlet.pdf` (A4, `2.5 cm`, `بسمه تعالی` inner page only, Booktabs black tables) and canonical `تهمینه ابویی` (`abouei.t@ut.ac.ir`). |

---

## 6. Section D — `[DATA CONFLICTS & CONTRADICTIONS]`

| # | Parameter / Dimension | Conflicting Sources Side-by-Side | Resolution / Quarantine Action in `Startup_Sharifi_Ph2/` |
| :--- | :--- | :--- | :--- |
| 1 | **Bar & Core Geometry** | `Mirasa_Guidelines.md` & `CAD/`: `L = 900 mm`, bore `Ø46 mm`, core `Ø38 × 122 mm` (`2.5 kg`) vs. `Cost_Research`: `L = 960 mm`, bore `Ø48 mm`, core `Ø40 × 132 mm` (`2.986 kg` net / `3.491 kg` raw) | Reconciled financially using `Cost_Research` actual raw material quote (`616.03 MT`), while flagging the `900/Ø46/Ø38` vs. `960/Ø48/Ø40` conflict as an **Open WP-1 CAD Freeze Gate** across `BOM_COGS`, `Market_Analysis`, `RFB`, and `Engineering_Validation_Status.md`. |
| 2 | **Radial Clearance Gap** | Geometric difference `(Ø46 − Ø38)/2 = 4.0 mm` (and `(Ø48 − Ø40)/2 = 4.0 mm`) vs. functional spec **`0.75 mm` radial gap** | Flagged in `Market_Analysis` Table 1-3 & `Engineering_Validation_Status.md`: native CAD must explicitly model stepped bore / centering elastomer bushings to establish the `0.75 mm` annulus. |
| 3 | **PDMS Oil Volume** | `Mirasa_Guidelines.md`: **`~250 mL`** fill vs. `Cost_Research`: **`121.35 mL`** void volume | Treated `121.35 mL` as Cost Model basis (`Financials.xlsx`) and assigned final cavity volumetric fill check to WP-1 CAD freeze. |
| 4 | **System Taxonomy** | `Mirasa_Guidelines.md`: *"Semi-Active Tunable (`نیمه‌فعال`)"* vs. `Ph2_TechnicalComparison-Assumptions`: *"Mechanically Tunable Passive Dynamic Absorber + Sensor Guidance"* | **Adopted CPO scientific term (`جاذب غیرفعال قابل تنظیم با راهنمای حسگر`)** across all rebuilt `Startup_Sharifi_Ph2/` titles and prose. |
| 5 | **Damping Ratio `ζ` & Modal Mass `m_eq`** | `Mirasa_Guidelines.md` & `Cost_Research`: `ζ_opt ≈ 0.18` vs. `Simulations/`: `ζ = 0.0579`, `m1 = 21.0 kg`, `μ = 0.119` vs. `Ph2_TechnicalComparison`: cantilever `m_eq = 3.5–4.9 kg` (`μ ≈ 0.5–0.7`) | Identified `m1 = 21.0 kg` and `ζ = 0.0579` as uncalibrated simulation inputs; mandated `CAST` modal `FRF` + 3-grade `PDMS` free-decay tests (`TEST-001..004`) before design lock. |
| 6 | **Tuning Band (`130–210 Hz`) vs. Overhang `L/D`** | `Mirasa_Guidelines.md`: `130–210 Hz` target @ `L/D = 8` vs. `Ph2_TechnicalComparison` analytical check: `L/D=8 → ~129 Hz` ideal (`100–120 Hz` turret-compliant), `L/D=10 → <90 Hz` | Mandated 3D `FEA` + real lathe chuck/turret `FRF` (`X/Y`) in WP-1/WP-2 and explicit relaxation of lower frequency boundary for `L/D ≥ 8`. |
| 7 | **`TAM / SAM / SOM` & Unit Pricing** | Tahmineh (`2,500 / 875 / 12–85 @ 110 MT`) vs. Anahita (`80–140 / 40–70 / 8–15 @ $1,200`) vs. Besharat `Financials.xlsx` (`1,132.40 MT` @ `30%` margin) | Discarded `110 MT`, `$1,200`, `2,500`, `875`; combined `Rentech`-anchored `80–140 / 40–70 / 8–15` orgs with Besharat `1,132.40 MT` pricing (`90.6–317.1B / 45.3–158.5B / 9.1–34.0B Toman`), tagged `[فرض پژوهش]`. |
| 8 | **Timeline Horizon & Base Date** | Tahmineh `§3` GTM: **`12-month`** roadmap vs. `Mirasa_Guidelines.md` & `Cost_Research`: **`9-month`** Ph1+Ph2 horizon; Guidelines date **`۱۴۰۵/۰۹/۱۱`** vs. `Cost_Research` **`۱۴۰۵/۰۹/۱۲`** | Unified all `Startup_Sharifi_Ph2/` GTM tables, RFB milestones, and budgets onto the **`9-month`** Ph1+2 trajectory and canonical monetary base date **`۱۴۰۵/۰۹/۱۲`**. |
| 9 | **Attribution & Audit Hash Drift** | `Ph2_TechnicalComparison-Assumptions` blames Anahita for Tahmineh's `Stokes` typo; `Phase 2/Cost_Research/Research/Research_Log/excel_check.json` carries a stale SHA-256 checksum predating later Cost_Research edits | Corrected attribution in `DATA_VERIFICATION_REPORT.md` Section 2.3 and superseded `excel_check.json` check via live Excel COM recalculation & verification directly on `Startup_Sharifi_Ph2/Financials/Financials.xlsx`. |
