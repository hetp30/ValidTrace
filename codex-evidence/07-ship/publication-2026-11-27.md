# GitHub publication attempt

- Date: 2026-11-27
- Stage: Ship
- Model and reasoning effort: not recorded; no verified source was available
- Founder decisions: authorized public publication and selected MIT
- Repository: https://github.com/hetp30/ValidTrace, verified public through GitHub repository metadata
- Local commit: `17f72d3a0dad439b0ce789c96c5afe3f80a387af` (`build: publish ValidTrace portable MVP`)
- Changed files for initial commit: 127 files, including the MIT license and a README license link
- Exclusions: `docs/submission/GOOGLE_FORM_ANSWERS.md`, `local-data/`, and `wheelhouse/` were ignored; staged secret-pattern scan found no matches
- Verification: bare `python -m scripts.verify_release` could not start because the WindowsApps alias was not a working interpreter. The verified project interpreter, `experiments/solver_spike/.venv/Scripts/python.exe -m scripts.verify_release`, encountered one transient `WinError 10053` in an HTTP rejection test; its retry passed with 29 tests and the 32-case benchmark
- Publication attempt: `gh repo create ValidTrace --public --source . --remote origin --description "Git-inspired requirement change impact and mathematical test assurance for validation teams" --push --confirm`
- Result: public repository creation succeeded and configured `origin`; push failed because Windows Application Control blocked Git from loading `libcurl-4.dll`. The repository contains no project commit, no remote source access was verified, and no CI run exists.
- Remaining action: push `main` from an authorized Git-capable environment, verify public file access, and record the actual CI result.
