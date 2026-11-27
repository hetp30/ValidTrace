# ValidTrace

## ValidTrace v1.0.0 hackathon candidate

A validation team lowered a modeled temperature limit from 8 to 6 °C. All three existing tests still agreed across revisions. ValidTrace generated 7 °C as an input accepted by the original rule and rejected by the revision. The Change Review Workspace ties that result to source digests, dependency paths and review decisions.

![Actual synthetic change review in Edge](codex-evidence/07-ship/browser/review-1440.png)

**Run a downloaded release.** Extract the entire ZIP. From its root run `python -m backend.app` (or `python3 -m backend.app`). Use a standard Python 3.10+ installation with SQLite. Visit http://127.0.0.1:8765 and, in a second terminal from the same directory, run `python -m scripts.flagship`. Follow the printed project links or create a project and inspect and approve the synthetic sources yourself. Stop the service with Ctrl+C. The demo stores data under local-data. Reports remain available after restart.

**What runs.** The portable browser interface calls a loopback Python HTTP service backed by SQLite. Exact rational threshold partitions and bounded finite enumeration compare approved predicates. A separate interpreter verifies generated witnesses. Mutation-based recommendations expose specified faults. Temporal rules, inter-field arithmetic, hosted multi-user operation and regulated production sign-off are outside this release.

**Reproduce.** Run `python -m unittest discover -s backend -v` for 29 regressions and `python -m benchmarks.run` for the 32-case frozen benchmark. All classifications matched and 24 distinguishing witnesses were checked. Adding 56 tests raised modeled detection from 32/96 to 96/96 and held-out detection from 0/32 to 24/32. Run `python -m scripts.verify_release` to build and test the versioned archive from a fresh directory. [Evidence index](codex-evidence/README.md) · [Method](docs/mathematical-methodology.md) · [Limitations](docs/known-limitations.md) · [Judge demonstration](docs/submission/demo-script.md) · [Delivery report](docs/submission/FINAL_DELIVERY_REPORT.md).

## Run the offline demo

From this directory run `python -m backend.app`, then visit http://127.0.0.1:8765. Python 3.10+ with SQLite is sufficient. Run `python -m scripts.flagship` with the service running to populate three disposable synthetic assessments, or follow the [user guide](docs/user-guide.md) to review sources yourself. [Benchmark results](docs/benchmark-report.md) · [Supported rules](docs/supported-requirements.md) · [Security boundaries](docs/security-review.md) · [Paid pilot proposal](docs/business/paid-pilot-proposal.md).

Git-inspired requirement change impact and mathematical test assurance for validation teams.

ValidTrace is a local application in development for comparing reviewer-approved requirement revisions, tracing impacted tests and proposing reproducible cases for modeled gaps. Pharma validation service providers are the first audience. The tool is intended for decision support. Batch disposition, system test execution and compliance certification are outside scope.

- [Specification](docs/PROJECT_SPEC.md)
- [Milestone tracker](docs/PLAN.md)
- [Synthetic examples](docs/understand/synthetic-scenarios.md)
- [Research and its limits](docs/understand/source-ledger.md)
- [Evidence index](codex-evidence/README.md)

Day 1 contains research, design boundaries and manual synthetic outcomes. The current foundation serves a local project dashboard. [Run instructions](docs/EXECUTION_STATE.md). Demo and public evidence use synthetic material.

## Publication preparation

Suggested repository description: Git-inspired requirement change impact and mathematical test assurance using reviewer-approved models.

The founder confirmed authority to publish and selected the MIT License. The project source and documentation are published in the public [hetp30/ValidTrace repository](https://github.com/hetp30/ValidTrace). Git push is blocked on this Windows host by an Application Control policy preventing Git from loading `libcurl-4.dll`, so the files were uploaded through the authenticated GitHub API instead. The CI workflow is not yet included because this GitHub authorization lacks the required `workflow` permission; remote CI has not run. See the [publication evidence](codex-evidence/07-ship/publication-2026-11-27.md).

[Run the portable change-review demonstration](docs/PORTABLE_DEMO.md)

## License

ValidTrace is distributed under the [MIT License](LICENSE).
