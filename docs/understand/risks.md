# Risks and open questions

| Severity | Risk | Day 1 treatment and remaining verification |
|---|---|---|
| Critical | Client material leaks through anchors, exports, retained files, logs, model prompts or screenshots | Synthetic-only demo and evidence. Confirm authorization, approved storage, access and disposal before any eligible private evaluation. Pilot data stays out of external AI and public systems. |
| Critical | Untrusted content triggers execution or parser abuse | Treat files as data, use bounded typed DSL, no arbitrary execution, validate content and enforce size/resource limits. Implementation and security tests are future work. |
| Critical | False proof or compliance implication | Require human approval of source and mapping. Separate invalid, unsupported, unknown and actual system observations. Domain and fault model accompany each result. |
| Major | Stale approvals, wrong links or parameter units | Record source anchors and exact digests, invalidate on edits, review mapping and shared domain, disclose unresolved impact. |
| Major | Public demo data isolation or key leakage | Synthetic-only, no private uploads, read-only or isolated sessions, loopback by default, optional key server-side, no key required. Deployment/retention verification pending. |
| Major | Existing tools suffice or modeling costs more than it saves | Compare expert review and suggested tests against the incumbent, with false positives and modeling effort counted. Interviews pending. |
| Major | Organizer rules, IP, license or employment restrictions invalidate publication or commercialization | Verify written terms, author rights and third-party licenses. Founder sign-off before publication or pilot. |
| Major | Git metadata inaccessible in workspace | Managed sandbox denies initialization. Obtain writable Git metadata access and supply author identity before local commits. |
| Minor | Graph and density hinder accessibility | Keyboard navigation, readable contrast, labeled status, table fallback and stacked mobile views. Verify during UI milestone. |
