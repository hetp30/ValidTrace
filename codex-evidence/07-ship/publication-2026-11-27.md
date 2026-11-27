# GitHub publication

- Date: 2026-11-27
- Stage: Ship
- Model and reasoning effort: not recorded; no verified source was available
- Founder decisions: authorized public publication and selected MIT
- Repository: https://github.com/hetp30/ValidTrace, verified public through GitHub repository metadata and an anonymous README fetch
- Local project commits: `17f72d3a0dad439b0ce789c96c5afe3f80a387af` (`build: publish ValidTrace portable MVP`) and `0f19dbb68e237371a5571bc2a76576f1f9f70652` (`docs: record GitHub publication blocker`)
- Remote history at initial source upload: `de21b8bb4b60fb30327feb03878d8c6766ee82f8` (project) and `a432446108e457d5745de2e120f80ce6089170d9` (publication status); GitHub API commit IDs differ because the workflow requiring extra permission is excluded
- Initial published tree: recursive tree comparison matched all 127 expected project files except `.github/workflows/ci.yml`
- Exclusions: `docs/submission/GOOGLE_FORM_ANSWERS.md`, `local-data/`, and `wheelhouse/` are absent from the published tree; staged secret-pattern scan found no matches
- Verification: bare `python -m scripts.verify_release` could not start because the WindowsApps alias was not a working interpreter. The verified project interpreter, `experiments/solver_spike/.venv/Scripts/python.exe -m scripts.verify_release`, encountered one transient `WinError 10053` in an HTTP rejection test; its retry passed with 29 tests and the 32-case benchmark. A later clean-extraction run caught that the new README license link was missing from the archive; `scripts/package_portable.py` was updated to include `LICENSE`. The follow-up `experiments/solver_spike/.venv/Scripts/python.exe -m scripts.verify_release` passed: 121 payload files, 29 tests, 32 benchmark cases, and all three synthetic scenarios.
- Transport: the `gh` CLI created the public repository. Git push failed because Windows Application Control blocked Git from loading `libcurl-4.dll`; authenticated GitHub Git API endpoints uploaded and verified all blobs, trees, and commits for the published file set.
- CI: `.github/workflows/ci.yml` is not present in the remote repository because GitHub rejected tree creation for that path without the `workflow` permission. No remote CI run exists.
- Remaining action: authorize the GitHub CLI `workflow` permission, publish `.github/workflows/ci.yml`, and verify the resulting CI run.
