# Deliverables_RAR (Local-Only Compressed Submission Archives)

> **Git Policy:** All `*.rar` files are strictly excluded from Git via `.gitignore` and **never committed or pushed to GitHub**. Only this `README.md` is tracked in Git to document the local archive inventory and regeneration mapping.

---

## 1. Active Deliverable Archives (`Deliverables_RAR/`)

| Archive Filename | Phase | Status | Canonical Source Directories (for Regeneration) |
| :--- | :---: | :--- | :--- |
| `Startup_Sharifi_Ph1.rar` | Phase 1 | Active (Set B `960.0 mm`, `RFP-SAVD-1405-01-R2`) | `Phase 1/Deliverables/Startup_Sharifi_Ph1_Report.*`, `Phase 1/Deliverables/Startup_Sharifi_Ph1_RFP.*`, `Phase 1/References/`, `Phase 2/References/`, `Phase 2/CAD/`, `Phase 2/Simulations/` |
| `Startup_Sharifi_Ph2.rar` | Phase 2 | Active (`RFB-Mirasa-1405-09`, `RFB-SAVD-1405-02`, `Market_Analysis`, `Financials.xlsx`, `Mirasa_Pitch_Deck_Ph2.pdf` + `HTML_Pitch_Deck/` — `.pptx` removed per user request) | `Phase 2/Deliverables/` (`Market_Analysis/`, `RFB/`, `Financials/`) + `Phase 2/Pitch_Deck_HTML/` (`Mirasa_Pitch_Deck_Ph2.pdf`, `presentation/`) + `Phase 2/References/` + `Phase 2/CAD/` + `Phase 2/Simulations/` |
| `Mirasa_Pitch_Deck_Ph2_HTML.zip` | Phase 2 | Active (Shareable standalone 14-slide HTML Pitch Deck w/ `SLIDE-HOOK` video & Spacebar-synced HUD + static PDF preview + printable presenters' monologue script PDF + quick-start guide) | `Phase 2/Pitch_Deck_HTML/presentation/` + `Phase 2/Pitch_Deck_HTML/Mirasa_Pitch_Deck_Ph2.pdf` + `Phase 2/Pitch_Deck_HTML/Mirasa_Presenters_Script_Ph2.pdf` |
| `Startup_Sharifi_Ph3.rar` | Phase 3 | Planned (Final Defense & Business Plan) | `Phase 1/`, `Phase 2/`, `Phase 3/Deliverables/` (`Business_Plan/`, `Financials/`, `Presentations/`), `Phase 2/References/` |

---

## 2. Historical / Superseded Archives (`Deliverables_RAR/Archive/`)

| Archive Filename | Historical Snapshot |
| :--- | :--- |
| `Startup_Sharifi_Ph2_PitchDeck.rar` | Standalone HTML pitch deck archive for team sharing (now merged into `Startup_Sharifi_Ph2.rar`) |
| `Startup_Navidi_Ph1_PZT_1405-09-02.rar` | Initial Phase 1 submission (`۱۴۰۵/۰۹/۰۲`) based on the legacy PZT architecture (`1,350 MT`) |
| `Startup_Navidi_Ph1_PreUpgrade_v1.rar` | Pre-upgrade v1 Persian Phase 1 snapshot (`Phase 1/Archive/Pre_Upgrade_v1/`) |
| `Startup_Navidi_Ph1_English_v1.rar` | Initial English-language Phase 1 submission snapshot |

---

## 3. Regeneration Workflow

When rebuilding any `.rar` archive for university submission:
1. Assemble the required files into an ephemeral `_rar_staging/` folder at repository root (gitignored).
2. Exclude all internal governance/management docs (`AGENTS.md`, `DIRECTORY_PROTOCOL.md`, `USER_INSTRUCTIONS_AND_PREFERENCES.md`, `STARTUP_STATUS_AND_ROADMAP_REPORT.md`, `CHECKLIST_MIRASA_FIX_AND_COMPLETION.md`), `.git/`, `.agents/`, `__pycache__/`, LaTeX auxiliaries (`*.aux`, `*.log`, `*.out`), Office lock files (`~$*`), and audio files (`*.m4a`).
3. Compress `_rar_staging/` into `Deliverables_RAR/Startup_Sharifi_Ph<N>.rar`.
4. Verify archive integrity and contents, then immediately delete `_rar_staging/`.
