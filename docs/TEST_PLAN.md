# Verification and milestone dependencies

1. Dependency recovery: scripts/dev.py diagnose and install (or offline). Run unittest against the spike, demo VT-001 and independently validate the returned rational. Extend solver checks to VT-002/003. Never substitute fixture checks for solver execution.
2. Foundation: run scripts/dev.py test-foundation. Exercise real HTTP on loopback, temporary SQLite storage, project creation/list, invalid payload, foreign origin and explicit 503. Restart with the same database and compare records.
3. Before completing Prompt 04: install reviewed pinned web dependencies, test FastAPI entry point, build Next.js client, exercise keyboard and 390px layout in browser, verify clean container startup. Preserve actual commands and failures.
4. Prompt 05 requires verified feasibility and ready foundation. Check exact boundary behavior and property tests comparing independently expressed semantics. Invalid domain, unsupported expressions and unknown results must stay distinct.
5. Later release checks: import, approve, analyze, add suggested test, rerun and export. Include missing anchors, stale revisions, cycle handling and historical reproducibility. Benchmark held-out fixtures after freezing expectations.

Fixture oracles include VT-001 changed interval (6,8], VT-002 dropped calibration versus dropped authorization, and VT-003 operator 501 versus supervisor 1000. Witness membership matters; the solver may choose different valid inputs.

