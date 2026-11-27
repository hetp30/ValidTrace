# Review a requirement change

Start from the project root with Python 3.10+ and SQLite support. Run `python -m backend.app` and open http://127.0.0.1:8765. Set VALIDTRACE_PORT or VALIDTRACE_DB before startup for a separate port or database. On the existing Windows host the interpreter is `experiments/solver_spike/.venv/Scripts/python.exe`.

1. Create a project, open its name, and import the VT-001 sample. Expand each of the three entries. Inspect the Celsius bounds, original and revised expressions, CSV expectations, and source digests.
2. For a scripted demonstration select the synthetic test action checkbox. Approve the specific source revisions after inspection. Select old.json on the left, new.json on the right, and tests.csv as the suite.
3. Select exact rational threshold partitions for VT-001 or VT-002. Bounded enumeration is appropriate for VT-003. Assess the change. Compare the generated input with the individual test outcomes.
4. Inspect the mutation denominator, surviving faults, proposed inputs and expected decisions. The counterexample distinguishes revisions. An additional test can target a different fault in the revised rule. Review the report and download assessment JSON.
5. To test a correction, import updated content as another revision and approve it. Keep earlier reports for comparison. A stale snapshot retains its historical review but cannot receive a new disposition. Confirm inferred links explicitly to include them in dependency paths.
6. To populate three disposable projects at once, run `python -m scripts.flagship` with the same VALIDTRACE_PORT as the running service. This records synthetic approvals. Run `python -m unittest discover -s backend -v` and `python -m benchmarks.run` for regression and frozen benchmark checks.
