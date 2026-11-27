# Ship · 27 November 2026

Objective from the final 48-hour order: deliver a versioned, runnable portable candidate and verify it outside the development workspace. Codex inspected source and historical evidence, edited the packaging flow, ran terminal and HTTP checks, and exercised the browser workflow in a disposable Edge session. The standard-library architecture keeps native and package-manager restrictions outside the release path.

The original 28 portable regressions passed again. A subsequent review found that old snapshot formats could appear current while missing approval or link changes. The fix conservatively requires reassessment. The added legacy-format regression brought the suite to 29 passes (0 failures or skips). All seven native Z3 tests remain blocked, with zero executed.

The local clean-extraction gate runs with Python -E -S, verifies hashes and alert patterns, reads the startup documentation, executes the full suite and frozen benchmark, starts a new loopback process and database, and runs three HTTP demonstrations. Each witness is independently evaluated. The versioned ZIP, external SHA-256 file and machine-readable verification receipt are siblings in local-data. The archive contains its own INVENTORY.json.

The final browser replay created a synthetic project, imported and approved sources, assessed VT-001, downloaded the JSON and checked its contents. After restarting the service the report persisted. Importing a fourth source marked it stale. Confirmed input labels, Tab navigation and no horizontal overflow at 1440, 1024, 768 and 390 px. [Browser evidence](browser/workflow.json) · [All flagship results](flagship.json).

No Git reference or external release URL is available. Model and reasoning metadata remain unverified. Local Ship acceptance covers the runnable candidate only.
