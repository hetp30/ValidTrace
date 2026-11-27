# Continuation point | 27 November 2026

## Final delivery checkpoint

Run `python -m scripts.verify_release` to regenerate the release and its exact verification receipt. All three flagship demonstrations, 29 portable tests, frozen benchmark and browser replay succeeded. The next action requires a sanctioned Git destination and actual author identity. Following IP/licensing clearance and explicit publication authorization, verify authentication, create real commits, publish and independently open the repository, evidence and release links. Founder submits the form. [Final report](submission/FINAL_DELIVERY_REPORT.md). Earlier checkpoints follow.

## Current continuation point

Instructions 09–12 are verified for a controlled synthetic demonstration. The running demo was verified on port 8766. For a fresh environment follow the [user guide](user-guide.md). Tests, scenario exports, benchmark and browser evidence are recorded in the [release run](../codex-evidence/04-test/release-run.md). Next dependency is founder-authorized access to a Git-capable workspace, eligibility/IP review and separate publication approval. No transfer or Instruction 13 action has been taken. Native Z3 remains a separate blocked milestone.

## Historical checkpoint before the portable release decision

For Instruction 02-C, resume on an authorized Windows host that permits the pinned native library, or after policy approval for the installed DLL. From the project root run `experiments/solver_spike/.venv/Scripts/python.exe scripts/dev.py test-solver`. Require the seven tests, minimal SAT check and independently evaluated scenario witnesses before signing off native feasibility. Portable regression passed on the current workspace. [Current checkpoint](../codex-evidence/01-understand/native-gate-recheck.md)

## Current portable path, 26 November 2026

02 BLOCKED on sanctioned native execution. 03 independent design delivered, human sign-off pending. 04 PARTIAL: portable service and browser project creation verified; FastAPI/Next/Docker execution remains pending. 05 PARTIAL: typed exact evaluation and finite verification executed; native integration unverified. 06 COMPLETED within supported bounded portfolio; continuous candidate generation unavailable. 07 COMPLETED for JSON/CSV/TXT imports. 08 PARTIAL: immutable document history, explicit impact, approved comparison, report review and stale snapshots implemented; inferred link approval and finer-grained invalidation deferred. 09 PARTIAL: portable browser journey through import/source review verified; browser approval-to-download and mobile testing pending.

Continue with native feasibility on an authorized host and target-stack regression. Local demo and repeatable checks: [portable demo](PORTABLE_DEMO.md). [Build evidence](../codex-evidence/03-build/portable-05-09.md). Historical state before portable execution follows.

| Instruction | State |
|---|---|
| 02 | Official wheels installed. Windows Application Control blocks libz3.dll (4551). Zero solver tests and zero solver witnesses. Obtain sanctioned execution for the DLL, run the original seven tests, minimal SAT check and VT-001/002/003 demos. |
| 03 | Independent design deliverables written. Solver assumptions and human review remain open. |
| 04 | Local foundation operational with HTTP/SQLite tests. Target-stack and browser verification remain partial. |
| 05 | Pending verified solver behavior and ready foundation. |
| 06 | Outside scope. |

From the project root use PowerShell:

```powershell
$p = '.\experiments\solver_spike\.venv\Scripts\python.exe'
& $p scripts/dev.py diagnose
& $p scripts/dev.py test-foundation
& $p scripts/dev.py serve
```

The preview listens at http://127.0.0.1:8765. VALIDTRACE_DB selects the local database; the default is local-data/workspace.sqlite3. Stop the preview with Ctrl+C. For a fresh environment run scripts/dev.py setup with the versioned Python 3.14 interpreter. Use download then offline for the pinned solver dependencies. After policy approval run test-solver and experiments/solver_spike/scenarios.py. Verify the returned model independently before recording feasibility. For frontend integration the intended origin is http://127.0.0.1:3000. Finish package locking, Next build, browser smoke and Compose verification before declaring Prompt 04 complete. Git metadata permissions and author identity are separate from application execution.

FastAPI 0.121.3 and Uvicorn 0.38.0 installed offline. Import of the ASGI entry point failed because Application Control blocked _pydantic_core. The dependency-free preview is the verified local entry point. The full Windows environment is recorded in experiments/solver_spike/workspace-win-amd64.lock.
