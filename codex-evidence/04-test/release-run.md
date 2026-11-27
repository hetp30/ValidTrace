# Portable acceptance run, 27 November 2026

| Command or capability | Result |
|---|---|
| python -m unittest discover -s backend -v | 28 passed in 6.887 s after one test-harness correction. Seven domain, three import, two mutation, one workflow, eight symbolic, four HTTP/storage and three release regressions. |
| python -m scripts.flagship --output codex-evidence/04-test/flagship.json | Three HTTP projects imported, synthetic sources approved, assessed and reviewed. Distinguishing inputs and recommended expectations checked independently using the scenario definitions. |
| python -m benchmarks.run | Frozen SHA validated, 32/32 classified correctly, 24 witnesses and eight equivalents. |
| python -m benchmarks.recommendation_audit | Exact per-case cover counts sum to 56. All 96 modeled faults remain detectable with that addition. |
| node scripts/browser-check.mjs | Headless Edge completed project creation, import, source approval, revision comparison, findings review, JSON download and content validation. Retrieved the report through a restarted service. A newly imported revision marked it stale, retained four source records and disabled further review of the old report. |

The browser integration initially failed because the native browser control pipe was unavailable and an ephemeral debugging session stopped responding. A disposable loopback Edge session succeeded. The first viewport assertion incorrectly compared content width with the window including its scrollbar. The corrected check compares content to the client area and verifies the requested window width independently. All four sizes passed. Label checks covered inputs and selects, and Tab moved focus between navigation links. Screen-reader behavior and a comprehensive accessibility audit remain open.

[Browser capture and report ID](browser/workflow.json) · [Flagship machine results](flagship.json) · [Benchmark replay](benchmark-replay.json) · [Recommendation audit](recommendation-audit.json). Native Z3 test count remains zero.
