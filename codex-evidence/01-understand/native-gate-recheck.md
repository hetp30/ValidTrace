# Native feasibility checkpoint, 27 November 2026

Later portable release testing used independent exact symbolic and finite engines. The native gate recorded here remains blocked. [Portable evidence](../04-test/release-run.md).

Working directory verified as D:\ValidTraceAI. The prior [dependency recovery record](dependency-recovery-02c.md) documents the proxy timeout, approval rejection, official wheel download and successful offline installation. This session reused that environment. Model variant and reasoning setting unverified.

Commands below used the project virtual environment.

| Command | Observed result |
|---|---|
| `python scripts/dev.py diagnose` and `python -m pip check` | Python 3.14.6, z3-solver 4.15.4.0, pytest 9.0.2, no broken requirements. No locally built wheels cached. Official wheels present in the project wheelhouse. |
| `ctypes.WinDLL(str(dll))` on the installed libz3.dll | OSError: [WinError 4551] An Application Control policy has blocked this file |
| `python -m pytest -q experiments/solver_spike` | Exit 2, one collection error importing z3 in test_spike.py, zero test bodies executed and zero native witnesses. |
| `python -m unittest discover -s backend -p 'test_*.py' -v` | 25 passed in 3.002 s. Loopback HTTP, storage restart, invalid request handling, exact symbolic and finite-domain checks ran. The finite VT-003 comparison returned n=501, role=operator, old true and new false. |
| `git status --short --branch` | Fatal: not a git repository. Escalation for `git init -b main` rejected before execution because sandbox_approval is false. No SHA. |

The spike's 18 independently checked fixture rows belong to the previous session. No Python reinstall, dependency change, network exception, publication or later milestone initiation occurred in this checkpoint. Node 24.22.3 executed via its installed command version listing; npm was absent from command discovery. The previous FastAPI import failure for _pydantic_core remains open.
