# Engineering and mathematical review

## Final pass

Medium finding corrected: legacy reports with document-only snapshots lacked approval/link history and could appear eligible for a fresh disposition. They now remain accessible as stale and require reassessment. The dedicated migration regression and full 29-test suite passed. The final archive check screened private registration data, common credential patterns, archive paths and digests. A historical interpreter path was anonymized to remove a local account identifier. Rechecked changed snapshot logic, HTTP service, clean installation and browser review transitions after the fix.

Scope is the offline, single-user synthetic demonstration. Review covered backend/app.py, repository.py, verification.py, mutations.py and the two portable HTML entry points. The WSGI server binds loopback. Data-derived UI text uses textContent and SQL values are bound parameters. Imports accept content with bounded names, formats and sizes. Only fixed synthetic sample names are read from disk. The DSL compiles to a fixed set of Python comparison functions. Uploaded strings are never evaluated as code.

| Severity | Finding and disposition |
|---|---|
| High outside local scope | Any process with access to the local service can propose, approve or review. Actor labels are self-declared. Multi-user deployment, hostile local processes and authenticated QA sign-off are outside the approved boundary. |
| Medium | Removed unnecessary cross-origin permission for another localhost port. Foreign origins, unexpected Host, oversized requests and media types have HTTP regressions. Frame embedding is denied. |
| Medium | Project creation accepted duplicate JSON keys inconsistently with revision ingestion. Both now use strict parsing. Malformed and duplicate inputs have regressions. |
| Medium | A valid long enum could incorrectly produce a symbolic resource-limit result. The numeric-length guard now applies only to rational representatives. A regression exercises a 64-character enum. |
| Medium | Database growth and repeated valid requests can affect local availability. Keep demos disposable and trusted. There is no quota for lifetime project history. The expression, Cartesian product and mutation budgets bound individual analyses. |
| Low | Source content, approvals, report downloads and screenshots may reveal inputs. Use synthetic data for demos. The database and exported files rely on host access controls. Digests identify snapshots but provide no signature or independent tamper evidence. |

Project-scoped transactions serialize writes. Approvals bind document IDs and digests. Review actions refuse stale snapshots. Confirmed inferences refer to approved current endpoints. Earlier revisions and review actions persist. The independent evaluator shares numeric conversion with the search engine, so the three witnesses were additionally checked by scenario-specific predicates. The regression suite exercises unsupported domains and wrong expected values. This review supports the trusted local demo only. No production compliance, electronic signature or customer security assessment is asserted.
