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

*(Note: See [`Mirasa_Guidelines.md`](./Mirasa_Guidelines.md) for the finalized technical baseline, team roles, and Phase 2 delivery specifications. Phase 1 archival documents reflect the initial active PZT concept prior to the Phase 2 architectural pivot and naming of Mirasa.)*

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
├── Meetings/                             # Persian meeting summaries (audio recordings kept local/gitignored)
│   └── Meeting_01_Summary.md
│
├── Shared Assets/                        # Mirasa brand identity, UT logos & system diagrams
│   ├── mirasa-logo.svg                   # Official Mirasa vector logo
│   ├── ut_logo.png
│   ├── active_vibration_cancellation_diagram.png
│   ├── diagram_chatter_stability_persian.png
│   └── diagram_savd_schematic_persian.png
│
├── Phase 1/                              # Phase 1: Initial Proposal, Technical Report & Updated RFP
│   ├── Deliverables/                     # Nov 23 PZT archive (Report & .rar) + Updated Mirasa SAVD RFP (R2)
│   ├── References/                       # Supporting papers and engineering datasheets
│   ├── Scripts/                          # Python generators for Phase 1 documents & figures
│   ├── Archive/                          # Pre-upgrade v1 & English proposal snapshots
│   └── README.md
│
├── Phase 2/                              # Phase 2: Engineering Models, Cost Research, Simulations & Technical Notes
│   ├── CAD/                              # Mechanical cross-section & longitudinal section drawings (Set B 960 mm)
│   ├── Simulations/                      # FRF, time-domain chatter & SLD Python simulations + plots (SF >= 1.5)
│   ├── Cost_Research/                    # Iran & US BOM/cost workbooks, data CSVs, sources & build scripts
│   ├── Archive/                          # Historical Market Analysis & RFB working drafts
│   └── README.md
│
├── Startup_Sharifi_Ph2/                  # Authoritative Submission-Ready Phase 2 Package
│   ├── Market_Analysis/                  # Formal Market Analysis report (Market_Analysis_Mirasa_Ph2.docx/.pdf)
│   ├── RFB/                              # Request for Funding Brief (RFB-SAVD-1405-02.docx/.pdf)
│   ├── Financials/                       # Financials.xlsx (8 live-formula sheets incl. Y1_Monthly_CashFlow)
│   ├── Pitch_Deck/                       # Midterm Pitch Deck (Pitch_Deck_Mirasa_Ph2.pptx/.pdf)
│   ├── References/                       # Updated Ph1 RFP (R2), CAD/Simulations, RFQ & Interview logs
│   └── STARTUP_STATUS_AND_ROADMAP_REPORT.md
│
├── Phase 3/                              # Phase 3: Comprehensive Business Plan & Final Defense
│   ├── Presentation_Plan/                # Final Defense Plans (3-min & 6-min/member PDFs by COO)
│   └── README.md
│
└── Phase 4/                              # Phase 4: Hardware Prototyping & Pilot Testing (Optional/Future)
    └── README.md
```
