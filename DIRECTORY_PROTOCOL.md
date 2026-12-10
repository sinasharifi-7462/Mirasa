# Mirasa Repository Directory & Deliverable Packaging Protocol

> **Authority:** Mandatory repository standard enforced by [`AGENTS.md`](./AGENTS.md) for all human contributors and AI agents. Any addition, relocation, or submission packaging **must** comply with this protocol.

---

## 1. Canonical Top-Level Directory Layout

Only the directories and governance documents listed below are permitted at repository root:

| Path (Root) | Purpose | Git / Packaging Rule |
| :--- | :--- | :--- |
| `00_Guidelines & References/` | Official UT course guidelines, templates, forms & `Pamphlet.pdf` | Tracked in Git; excluded from `.rar` |
| `Deliverables_RAR/` | **Central local-only store for all `.rar` submission archives** (plus `Archive/` for historical `.rar`s) | `README.md` tracked; **`*.rar` strictly gitignored** |
| `Meetings/` | Meeting summaries (`Meeting_XX_Summary.md`) & local audio (`*.m4a`) | Summaries tracked; **`*.m4a` gitignored** |
| `Phase 1/` | All Phase 1 source documents, deliverables, scripts, catalogs & archives | Tracked in Git |
| `Phase 2/` | All Phase 2 deliverables, CAD, simulations, cost research, pitch prep, references & archives | Tracked in Git |
| `Phase 3/` | All Phase 3 Business Plan, final defense plans, deliverables & archives | Tracked in Git |
| `Phase 4/` | Future hardware prototyping, modal testing & pilot logs | Tracked in Git |
| `Shared Assets/` | Project-wide brand logo (`mirasa-logo.svg`) and official UT emblem (`ut_logo.png`) | Tracked in Git |
| `.agents/` | Local agent workflow skills (`github-sync`, etc.) | Tracked in Git; excluded from `.rar` |
| Root governance `.md` files | `README.md`, `AGENTS.md`, `DIRECTORY_PROTOCOL.md`, `Mirasa_Guidelines.md`, `USER_INSTRUCTIONS_AND_PREFERENCES.md`, `STARTUP_STATUS_AND_ROADMAP_REPORT.md`, `CHECKLIST_MIRASA_FIX_AND_COMPLETION.md` | Tracked in Git; **excluded from `.rar` submissions** |

> **Hard Rule 1 (No Split Phase Folders at Root):** Never create `Startup_Sharifi_Ph1/`, `Startup_Sharifi_Ph2/`, `Startup_Sharifi_Ph3/`, or any phase deliverable/submission folder at repository root. All files belonging to Phase $N$ must reside inside `Phase N/`.

---

## 2. Canonical Per-Phase Directory Anatomy (`Phase N/`)

Every `Phase N/` directory must follow this clean separation of concerns:

```text
Phase N/
├── README.md          # Up-to-date phase index (must always match files on disk)
├── Deliverables/      # Official submission-ready files (.pdf, .docx, .xlsx, .pptx, .tex, .md)
├── References/        # Supporting evidence, catalogs, RFQs, test logs, interviews, tech comparisons
├── <Working_Dirs>/    # Engineering & prep folders (e.g., CAD/, Simulations/, Cost_Research/, Pitch_Deck_Prep/, Presentation_Plan/, Scripts/)
└── Archive/           # Superseded drafts and historical snapshots for this phase only
```

### Hard Rules for `Phase N/`:
1. **No loose deliverable files in `Phase N/` root:** Only `README.md` and subdirectories may sit directly inside `Phase N/`. Technical notes, reports, and comparison docs belong in `References/` or `Deliverables/`.
2. **No `.rar` files inside `Phase N/`:** Compressed `.rar` packages belong exclusively in `Deliverables_RAR/` (active) or `Deliverables_RAR/Archive/` (historical).
3. **No unpacked staging folders in `Deliverables/` or `Phase N/`:** Never commit extracted submission copies (such as `Startup_Sharifi_Ph1/` or `Startup_Sharifi_Ph2/`) alongside canonical files.
4. **Keep `Archive/` read-only for history:** Move superseded drafts into a descriptive subfolder inside `Phase N/Archive/` rather than leaving outdated drafts in `Deliverables/` or `References/`.

---

## 3. Single Source of Truth (SSOT) & Anti-Duplication Rule

Do not copy binary assets, engineering models, or reference documents across phases or subdirectories. Every shared artifact has **one canonical owner**:

| Artifact Category | Canonical SSOT Location | Cross-Phase Policy |
| :--- | :--- | :--- |
| Brand & University Logos | `Shared Assets/` | Link or reference from `Shared Assets/` *(only minimal local `figures/` strictly needed by XeLaTeX relative paths in `Phase 1/Deliverables/figures/` are permitted)* |
| Set B Mechanical CAD & FEA Specs | `Phase 2/CAD/` | Reference via relative links; do not duplicate into `Phase 1/References/` or `Phase 3/` |
| Set B Dynamic Simulations & Plots | `Phase 2/Simulations/` | Reference via relative links; do not duplicate across phases |
| Master Financial Model (`Financials.xlsx`) | `Phase 2/Deliverables/Financials/Financials.xlsx` *(until Phase 3 `Financials/` supersedes it)* | Update in place; legacy cost drafts remain in `Phase 2/Cost_Research/Deliverables/` with clear deprecation notice |
| Master Research Bibliography, RFQs & Validation Status | `Phase 2/References/` | Phase 1 `References/README_References_Catalog.md` links to `../../Phase 2/References/` |
| Technical Comparison & Assumptions | `Phase 2/References/Technical_Comparison/` | Keep out of `Phase 2/` root |

---

## 4. Central Deliverable `.rar` Policy (`Deliverables_RAR/`)

1. **Git Exclusion:** `.gitignore` ignores `*.rar` and `_rar_staging/` everywhere in the repository. **`.rar` archives must NEVER be committed or pushed to GitHub.** Only `Deliverables_RAR/README.md` is tracked.
2. **Central Storage:**
   - **Active submissions:** `Deliverables_RAR/Startup_Sharifi_Ph1.rar`, `Deliverables_RAR/Startup_Sharifi_Ph2.rar`, and future `Deliverables_RAR/Startup_Sharifi_Ph3.rar`.
   - **Historical / superseded `.rar`s:** `Deliverables_RAR/Archive/` with clear disambiguating suffixes (e.g., `Startup_Navidi_Ph1_PZT_1405-09-02.rar`, `Startup_Navidi_Ph1_PreUpgrade_v1.rar`, `Startup_Navidi_Ph1_English_v1.rar`).
3. **Ephemeral Packaging Workflow:**
   - Create temporary `_rar_staging/` at repository root (gitignored).
   - Copy the required canonical files from `Phase N/` into the university-mandated folder layout inside `_rar_staging/`.
   - Compress into `Deliverables_RAR/Startup_Sharifi_Ph<N>.rar`.
   - Verify archive opens cleanly and matches expected contents.
   - **Immediately delete `_rar_staging/`** once compressed.
4. **Mandatory Exclusions from Every Submission `.rar`:**
   - Root governance/internal docs (`AGENTS.md`, `DIRECTORY_PROTOCOL.md`, `USER_INSTRUCTIONS_AND_PREFERENCES.md`, `STARTUP_STATUS_AND_ROADMAP_REPORT.md`, `CHECKLIST_MIRASA_FIX_AND_COMPLETION.md`)
   - `.git/`, `.agents/`, `__pycache__/`, `*.pyc`
   - LaTeX build auxiliaries (`*.aux`, `*.bbl`, `*.blg`, `*.fdb_latexmk`, `*.fls`, `*.log`, `*.out`, `*.synctex.gz`)
   - Office temporary lock files (`~$*`)
   - Audio recordings (`*.m4a`, etc.)

### Submission Assembly Manifests (Assembled on Demand via `_rar_staging/`)
- **`Deliverables_RAR/Startup_Sharifi_Ph1.rar`**:
  - `01_گزارش_موضوع_Report/` <- `Phase 1/Deliverables/Startup_Sharifi_Ph1_Report.{pdf,docx,tex,md}`, `.sty`, required `figures/`
  - `02_درخواست_پروپوزال_RFP/` <- `Phase 1/Deliverables/Startup_Sharifi_Ph1_RFP.{pdf,docx,tex,md}`, `.sty`, required `figures/`
  - `03_مستندات_پشتیبان_References/` <- `Phase 1/References/*`, `Phase 2/CAD/*`, `Phase 2/Simulations/*`, `Phase 2/References/Engineering_Validation_Status.md`, `Phase 2/References/Supplier_RFQ_Requests.md`, `Phase 2/References/فهرست منابع پژوهش.pdf`
- **`Deliverables_RAR/Startup_Sharifi_Ph2.rar`**:
  - `Market_Analysis/` <- `Phase 2/Deliverables/Market_Analysis/*`
  - `RFB/` <- `Phase 2/Deliverables/RFB/*`
  - `Financials/` <- `Phase 2/Deliverables/Financials/*`
  - `Pitch_Deck/` <- `Phase 2/Deliverables/Pitch_Deck/*`
  - `References/` <- `Phase 2/References/*` (excluding `Technical_Comparison/` if internal-only, or as specified) + `Phase 2/CAD/*` + `Phase 2/Simulations/*`
- **`Deliverables_RAR/Startup_Sharifi_Ph3.rar`** *(Planned)*:
  - `Phase1/`, `Phase2/`, `Business_Plan/`, `Financials/`, `Presentations/`, `References/` assembled from canonical `Phase 1/`, `Phase 2/`, and `Phase 3/Deliverables/`.

---

## 5. File Hygiene, Naming Conventions & Archival Rules

- **Deliverable Naming (Team Lead Surname):** All active deliverables and `.rar` archives across every phase must use the current Team Lead surname **`Sharifi`** (`Startup_Sharifi_Ph<N>_*` / `Startup_Sharifi_Ph<N>.rar`), never legacy `Navidi` prefixes (which belong strictly to historical `Archive/` snapshots).
- **Dates:** Use `YYYY/MM/DD` in Persian/English prose and tables (Jalali `۱۴۰۵/۰۹/۱۲`); use `YYYY-MM-DD` in filenames where applicable.
- **Documentation Sync:** Whenever a file or directory is added, moved, renamed, or archived, update the relevant `README.md` (and `Deliverables_RAR/README.md` if an archive changed) in the same commit.
- **Clean Working Tree:** Delete LaTeX auxiliaries (`*.aux`, `*.log`, `*.out`) and Python `__pycache__/` folders after builds; never leave temporary scratch files in phase directories.

---

## 6. Pre-Commit & Pre-Submission Audit Checklist

Run these checks before committing or generating a submission `.rar`:

1. **No tracked `.rar` files:**
   ```powershell
   git ls-files "*.rar"   # Must return empty
   ```
2. **All `.rar` files live only in `Deliverables_RAR/`:**
   ```powershell
   Get-ChildItem -Recurse -Filter "*.rar" | Select-Object FullName   # Only under Deliverables_RAR\
   ```
3. **No root phase/submission folders or unpacked staging dirs:**
   ```powershell
   Test-Path "Startup_Sharifi_Ph2"; Test-Path "_rar_staging"; Test-Path "Phase 1/Deliverables/Startup_Sharifi_Ph1"   # All False
   ```
4. **No ignored-pattern clutter left on disk:**
   ```powershell
   git status --ignored -s   # Only intentional local audio (*.m4a) and Deliverables_RAR/*.rar
   ```
5. **Sync via `github-sync` skill** (`git status -s`, stage, commit, `git pull --rebase origin main`, `git push origin main`).
