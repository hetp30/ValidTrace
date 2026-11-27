# User journeys

| Actor | Workflow and decision | Recovery and feedback |
|---|---|---|
| Validation engineer | Launch synthetic demo or create local project, import baseline and revision plus tests, verify source links, approve rule/mapping and run change and test analysis. | Report rejected input by row, missing anchors, incompatible units and unsupported logic. Allow correction and explicit reapproval. |
| QA reviewer | Compare revisions side by side, inspect direct and inferred impact, review witness with old/new outcomes, choose or reject candidate tests with rationale. | Show invalid domain, timeout and unknown status clearly. Use graph table fallback. Revised input invalidates stale approvals, with historic run preserved. |
| Services delivery lead | Review a traceable summary, authorize an offline synthetic or eligible package evaluation, track accepted gaps and effort versus baseline. | Escalate source permissions and route QA decisions to the established process. Avoid presenting draft evidence as executed tests. |
| Judge | Load VT-001 sample without key, inspect linked tests, witness and proposed case, add the case, rerun and inspect report. | Label sample data and actual measured results. Expose loading, empty and error states. Provide reproducible run instructions once shipped. |

Design direction follows the spec: split revision view, keyboard-accessible evidence panel, text statuses, 390px stacked layout and approved source links. JSON/CSV first. Proposed local architecture and security boundaries remain for Prompt 03. No UI or deployment in Day 1.
