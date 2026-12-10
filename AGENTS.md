# Project Repository & GitHub Synchronization Rules

- **User Instructions & Preferences (Primary Go-To):** Always read and strictly obey [`USER_INSTRUCTIONS_AND_PREFERENCES.md`](./USER_INSTRUCTIONS_AND_PREFERENCES.md) before performing any task, and update it immediately whenever Sina Sharifi issues new instructions or preferences.
- **GitHub Remote**: This project is linked to `https://github.com/sinasharifi-7462/Mirasa.git`.
- **Directory & Packaging Governance**: Strictly obey [`DIRECTORY_PROTOCOL.md`](./DIRECTORY_PROTOCOL.md). Never create phase deliverable/submission folders (such as `Startup_Sharifi_Ph2/`) at repository root, never commit duplicate unpacked staging directories, never commit or push `*.rar` files (all `.rar` archives live locally in `Deliverables_RAR/` and are gitignored), and keep phase `README.md` indexes synchronized with disk layout.
- **Continuous Tracking**: Whenever deliverables, scripts, documentation, or phase updates are added or modified, invoke the `github-sync` workflow to ensure the remote GitHub repository is kept up to date.
- **Hygiene**: Never force push (`git push -f`). Respect `.gitignore` rules and keep binary or media files properly documented.
