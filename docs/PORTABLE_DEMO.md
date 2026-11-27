# Run the portable assessment workspace

Use the [current user guide](user-guide.md) and [flagship script](business/demo-script.md). Select exact partitions for continuous VT-001 and VT-002 and finite enumeration for VT-003. The earlier finite-only walkthrough below documents the original fallback.

Python 3.10+ with SQLite support is sufficient for the local service. From the repository root run `python -m backend.app` on Windows, or `python3 -m backend.app` on Linux/macOS. Open http://127.0.0.1:8765. In the existing Windows workspace use the interpreter under experiments/solver_spike/.venv/Scripts. Use VALIDTRACE_DB for a local database path. The service binds only to loopback.

1. Create a project and open its link. Choose a synthetic scenario and select **Import sample for review**. This records two JSON requirements and one CSV test suite as immutable sources.
2. Expand each source. Check its stable requirement mapping, digest, units, bounds and content before approving. An edited source is a new import with a new ID and independent approval.
3. Select the intended original, revised and test sources. Select bounded exhaustive enumeration and assess. Exact test expectations and any independently checked witness appear in the report. Only finite domains of at most 8192 assignments are enumerable. VT-001/002 have rational ranges; their supplied tests are evaluated directly. VT-003 supports complete finite reasoning.
4. Inspect affected explicit dependencies, selected cases and the mutation denominator. The score covers detected plus known surviving mutants. Equivalent, unsupported, unresolved and truncation statuses are separately disclosed. Review the report and download its JSON snapshot.
5. To evaluate additional cases, import an extended CSV as a new source revision and approve it. Rerun with that test suite. Prior reports persist and are marked stale conservatively when project documents change.

Run portable regression tests with `python -m unittest discover -s backend -v`. For an authorized native environment, create a venv, install experiments/solver_spike/requirements.txt for that OS, then run pytest, spike.py and scenarios.py in the spike directory. The Windows lockfile applies to Windows x64. Windows wheels are platform-specific. A native run still requires actual results and integration before enabling the Z3 option.

Private single-user deployment is the current boundary. Organization-level tenancy, customer integrations, licensing and sales remain future decisions. No paid API key required.

