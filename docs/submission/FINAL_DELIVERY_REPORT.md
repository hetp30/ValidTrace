# ValidTrace v1.0.0 hackathon delivery

**27 November 2026.** The runnable local product passes its trusted single-user, synthetic release gate. The public hackathon submission remains blocked. Commercial readiness covers discovery and a controlled synthetic demonstration. Customer material requires separate authorization and security terms.

| Check | Result |
|---|---|
| Product | Git-inspired source revision history, reviewed dependencies, exact symbolic and bounded finite analysis, independently checked witnesses, mutation adequacy and exportable findings. |
| Local service | http://127.0.0.1:8767/ during final verification. Extracted copies default to port 8765. |
| Regression | 29 collected, executed and passed. Zero portable failures, skips or blocks. Seven native tests blocked, zero executed. |
| VT-001 | Symbolic, 7 °C. Old accepts, revised rejects. Six of nine modeled faults detected by existing tests. Three additional tests recommended. |
| VT-002 | Symbolic, measurement 95 with valid calibration and authorization false. Old accepts, revised rejects. Existing tests detect 9/11. Two recommendations isolate the missing calibration and authorization conditions. |
| VT-003 | Finite, 501 credits for operator. Old accepts, revised rejects. Existing tests detect 13/18. Four additional tests recommended. |
| Benchmark | 32/32 correct, 24 independently checked differences, eight equivalents, no false positives or negatives. Modeled detection rose from 32/96 to 96/96 using 56 additional tests. Held-out detection rose from 0/32 to 24/32. |
| Browser | Edge completed synthetic approval through file download, server restart, retrieval and stale-report rejection. Four viewport sizes, form labels and a keyboard focus transition verified. Screen-reader verification pending. |
| Review | Legacy snapshots now require reassessment. Regression and clean-extraction verification passed after correction. No unresolved critical or high issue for trusted local synthetic use. Actor labels and SQLite records are not authenticated signatures. |
| Documentation and commercial | User and technical guides, limits, research, screenshots, three-minute judge script, pilot proposal, discovery guide, pricing hypotheses and independent startup roadmap complete locally. Demand and willingness to pay remain unverified. |
| Lifecycle | Understand research and assumptions recorded. Plan architecture accepted. Build delivered. Test passed. Review completed in local scope. Document delivered. Ship verified as local ZIP. Automate verified locally, remote CI pending. |
| Git and public links | Source and documentation are anonymously visible at https://github.com/hetp30/ValidTrace. The initial API-published revision is `a432446108e457d5745de2e120f80ce6089170d9`; a follow-up adds LICENSE to the clean ZIP and updates publication evidence. The verified initial tree matched all 127 expected project paths except `.github/workflows/ci.yml`, which requires the ungranted `workflow` permission. Private registration worksheet and local data are absent. Git push is blocked by Windows Application Control (`libcurl-4.dll`), so files are uploaded using the authenticated GitHub API. Remote CI has not run. Founder confirmed publication authority and selected MIT. See [publication evidence](../../codex-evidence/07-ship/publication-2026-11-27.md). |
| Package | local-data/ValidTrace-v1.0.0-hackathon.zip with sibling .sha256 and .verification.json. Command: python -m scripts.verify_release. Archive includes source, assets, fixtures, CI, tests, docs, evidence and file-level inventory. |
| Form | Private worksheet at docs/submission/GOOGLE_FORM_ANSWERS.md. Registered email and public links blocked. No automatic submission. |

**Next action.** Grant the GitHub CLI `workflow` permission and add `.github/workflows/ci.yml` through the authenticated GitHub API (or push from an authorized Git-capable environment), then verify the workflow run. The public source files were anonymously verified. Keep the registration worksheet excluded. Record model/effort only if visible in the original sessions. Founder submission remains separate; no external outreach or form submission was performed.
