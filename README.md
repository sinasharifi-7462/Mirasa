# Mirasa (میراسا) — Smart Tunable Vibration-Damped Boring & Turning Bar
### Mechanical Vibrations Startup Simulation Project

**Startup Name:** **Mirasa (میراسا)**  
**Course:** Mechanical Vibrations (Fall 2026 / نیم‌سال اول تحصیلی ۱۴۰۶-۱۴۰۵)  
**Institution:** University of Tehran, Faculty of Engineering, School of Mechanical Engineering  
**Research Center:** Center of Advanced Systems and Technologies (CAST)  
**Course Instructor & Advisor:** Prof. Aghil Yousefi-Koma  
**Project Mentors & Advisors:** Eng. Mojarradi, Eng. Pourmand  

---

## Project Overview

Machining massive flexible axisymmetric components (such as gas/steam turbine rotors, marine drive shafts, and petrochemical vessels with $L/D > 8$) triggers severe regenerative chatter due to low flexural stiffness and shifting modal characteristics. Conventional steady rests (linets) cannot be applied due to stepped profiles, blade slots, internal boring constraints, and rough as-forged outer skins.

**Mirasa** develops a stationary **Smart Tunable Vibration-Damped Boring/Turning Bar (SAVD)** combining:
1. A high-density **tungsten heavy-alloy absorber core ($\text{W-Ni-Fe}$, $\varnothing 40 \times 132\text{ mm}$, $m_d = 2.986\text{ kg}$ at $18.0\text{ g/cm}^3$)** inside a honed AISI 4140 bar cavity ($D = 80\text{ mm}$, $L_{\text{total}} = 960\text{ mm}$, overhang $640\text{ mm}$ / $L/D = 8$, shank $320\text{ mm}$ / $4D$, internal bore $\varnothing 48\text{ mm}$ / $16\text{ mm}$ wall).
2. **Viton/FKM elastomeric spring rings** immersed in **$121.35\text{ mL}$ of viscous silicone oil ($\text{PDMS}$, $10{,}000\text{ cSt}$)** with a **$0.75\text{ mm}$ radial clearance gap** established via a stepped bore / PTFE centering sleeve.
3. A **rear axial preload screw ($\text{M}16 \times 1.5$)** with a `51102` thrust bearing and $\varnothing 12\text{ mm}$ pushrod (`MECH-014`) to continuously tune absorber stiffness ($k$) and natural frequency ($130\text{--}210\text{ Hz}$).
4. A **rear-flange industrial accelerometer & FFT guidance display** that directs the operator to the exact tuning setting.

*(Note: See [`Mirasa_Guidelines.md`](./Mirasa_Guidelines.md) for the master startup spec and UT guidelines, [`USER_INSTRUCTIONS_AND_PREFERENCES.md`](./USER_INSTRUCTIONS_AND_PREFERENCES.md) for Sina's rules, [`Phase 2/Pitch_Deck_HTML/MENTOR_GUIDELINES.md`](./Phase%202/Pitch_Deck_HTML/MENTOR_GUIDELINES.md) for the `2026-12-19` mentor directives, [`Phase 2/Pitch_Deck_HTML/SLIDE_REFINEMENT_CHECKLIST.md`](./Phase%202/Pitch_Deck_HTML/SLIDE_REFINEMENT_CHECKLIST.md) for the 65" TV @ 7 m refinement tracker, and [`DIRECTORY_PROTOCOL.md`](./DIRECTORY_PROTOCOL.md) for the repository directory & `.rar` packaging protocol. Locked baseline (`۱۴۰۵/۰۹/۱۲`, FX `299,700 Toman/USD`; COO OpEx review `۱۴۰۵/۰۹/۱۷`; **mentor revision `۱۴۰۵/۰۹/۲۸` live-synced `2026-12-20`**): **`20% COO` contingency (`4,640.14 MT` 9-month cash = `985.34 MT` Ph1 + `3,654.81 MT` Ph2; `4,757.42 MT` Economic NRE; `11,547.03 MT` Ph3)**, **Row 5 commercial/LabsNet lab `281.49 MT` (`134.70 MT` Ph3; free UT lab removed)**, **Row 6 Marketing = `180.00 MT` in 9-month budget (`41.63 MT` `OHD-010` in Phase 3)**, **`25%` Preferred Seed Equity offer**, and **custom `FKM` mold tooling (`MECH-006/007`) explicitly excluded (`0.00 MT`) from base Phase 1+2 budget pending pre-Phase-3 proforma**. The active Pitch Deck lives exclusively in [`Phase 2/Pitch_Deck_HTML/`](./Phase%202/Pitch_Deck_HTML/) [legacy `.pptx` removed].)*

---

## Project Team & Executive Roles

| Member | Student ID | Role | University Email |
| :--- | :---: | :--- | :--- |
| **Sina Sharifi** *(Team Lead)* | `810603264` | **Chief Executive Officer (CEO)** / مدیرعامل | `sharifi.s@ut.ac.ir` |
| **Amirali Navidi** | `810603319` | **Chief Technology Officer (CTO)** / مدیر ارشد فناوری | `navidi.amirali@ut.ac.ir` |
| **Mohammad Besharat** | `810602279` | **Chief Operating Officer (COO)** / مدیر ارشد عملیات | `besharat.m@ut.ac.ir` |
| **Saghi Asadi** | `810603211` | **Chief Product Officer (CPO)** / مدیر ارشد محصول | `asadi.s@ut.ac.ir` |
| **Tahmineh Abouei** | `810603204` | **Chief Marketing Officer (CMO)** / مدیر ارشد بازاریابی | `abouei.t@ut.ac.ir` |
| **Anahita Kakavand** | `810603291` | **Chief Business Development Officer (CBDO)** / مدیر توسعه کسب‌وکار | `kakavand.a@ut.ac.ir` |

---

## Directory Organization

```
Mirasa/
│
├── Mirasa_Guidelines.md                  # Master startup spec, technical baseline & Phase 2 plan
├── DIRECTORY_PROTOCOL.md                 # Mandatory directory layout, SSOT & .rar governance protocol
├── STARTUP_STATUS_AND_ROADMAP_REPORT.md  # Status, 100% import economics & 30/60/90-day roadmap (excluded from .rar)
├── CHECKLIST_MIRASA_FIX_AND_COMPLETION.md # Persistent R1–R6 fix & completion checklist (excluded from .rar)
├── README.md                             # Project overview and repository map
│
├── 00_Guidelines & References/           # Official UT guidelines, forms, PDF/MD templates & Pamphlet
│   ├── Pamphlet.pdf                      # University of Tehran technical writing manual
│   ├── UT_ENGINEERING_PAMPHLET_GUIDELINES.md
│   ├── Startup_Ph1..3_Guidelines.pdf & Startup_Guidelines_Phases_1-3.md
│   ├── RFP (Request For Proposal).{docx,pdf} & RFP-Form-Guide.{pdf,md}
│   ├── Proposal Template.{docx,pdf}, BP (Business Plan).{doc,pdf}
│   └── Academic Report.{docx,pdf}, Academic Presentation.pptx
│
├── Deliverables_RAR/                     # Central local-only .rar archives (*.rar gitignored; README.md tracked)
│   ├── Startup_Sharifi_Ph1.rar           # Local Phase 1 submission archive (not pushed to GitHub)
│   ├── Startup_Sharifi_Ph2.rar           # Local Phase 2 submission archive (not pushed to GitHub)
│   └── Archive/                          # Historical PZT / Pre-Upgrade / English v1 .rar snapshots
│
├── Meetings/                             # Persian meeting summaries (audio recordings kept local/gitignored)
│   └── Meeting_01_Summary.md
│
├── Shared Assets/                        # Mirasa brand identity & official UT emblem
│   ├── mirasa-logo.svg                   # Official Mirasa vector logo
│   └── ut_logo.png                       # Official University of Tehran emblem
│
├── Phase 1/                              # Phase 1: Updated Set B Report, Unified RFP (R2) & Reference Catalog
│   ├── Deliverables/                     # SAVD Set B 2-page Report & Unified RFP (R2)
│   ├── References/                       # Phase 1 reference catalog & inventory (links to Phase 2 SSOT)
│   ├── Scripts/                          # Python generators for Phase 1 documents & figures
│   ├── Archive/                          # Pre-upgrade v1, legacy PZT diagrams & synthetic ref snapshots
│   └── README.md
│
├── Phase 2/                              # Phase 2: All Deliverables, Engineering Models, References & Cost Research
│   ├── Deliverables/                     # Authoritative Submission-Ready Phase 2 Package
│   │   ├── Market_Analysis/              # Formal Market Analysis report (Market_Analysis_Mirasa_Ph2.md synced)
│   │   ├── RFB/                          # Request for Funding Brief (RFB-Mirasa-1405-09.{tex,pdf,md} synced)
│   │   ├── Financials/                   # Financials.xlsx + Financials.md (8 live-formula sheets, 4,640.14 MT)
│   │   └── Pitch_Deck/                   # Legacy PDF snapshot (.pptx removed)
│   ├── Pitch_Deck_HTML/                  # Active 13-slide HTML pitch deck, MENTOR_GUIDELINES.md & SLIDE_REFINEMENT_CHECKLIST.md
│   ├── References/                       # Ph1 RFP (R2), Technical Comparison, RFQ, Lab, Quotes & Interview logs
│   ├── CAD/                              # Canonical Set B (960 mm) CAD drawings, notes & FEA build spec
│   ├── Simulations/                      # Canonical FRF, time-domain chatter & SLD Python simulations + plots
│   ├── Cost_Research/                    # Iran & US BOM/cost workbooks, data CSVs, sources & build scripts
│   ├── Pitch_Deck_Prep/                  # Slide-by-slide spec, >=20pt charts & media cleanup manifest
│   ├── Archive/                          # Historical Market Analysis, RFB & legacy Set A CAD drafts
│   └── README.md
│
├── Phase 3/                              # Phase 3: Comprehensive Business Plan & Final Defense
│   ├── Presentation_Plan/                # Final Defense Plans (3-min & 6-min/member PDFs by COO)
│   └── README.md
│
└── Phase 4/                              # Phase 4: Hardware Prototyping & Pilot Testing (Optional/Future)
    └── README.md
```
