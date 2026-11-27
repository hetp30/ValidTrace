# Automate · 27 November 2026

The founder requested repeatable regressions, benchmark, documentation, secret screening and packaging checks. Codex implemented scripts/verify_release.py and .github/workflows/ci.yml. The push, pull-request and manual triggers run the same command on an Ubuntu runner. The workflow grants contents: read, pins checkout to a full commit, and disables persisted checkout credentials. No publication or upload step is configured.

The Python entry point verifies in a temporary directory, uses no site-packages, and discards the test database after stopping the server. It checks inventory, relative member names, forbidden content, common token patterns, documentation and README links. It reruns all portable regressions, compares every frozen benchmark metric except duration, and exercises the three actual HTTP scenarios. A failure exits nonzero. The final archive digest and observations are written to a sidecar JSON file.

Locally exercised with python -m scripts.verify_release on Windows. Remote Actions, Linux execution and GitHub status checks are pending publication. No CI run ID, commit, model variant or reasoning setting is asserted. No application dependencies or paid services are required.
