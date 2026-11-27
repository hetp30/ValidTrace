# Security architecture

The foundation runs on loopback with an explicit local database path. Local access assumes a trusted single user. A public deployment requires a separate synthetic-only environment and review.

| Boundary | Threat and control | Verification |
|---|---|---|
| Browser to local API | Cross-origin writes, rebound hostnames and oversized input. Restrict host/origin, require JSON and cap request bytes. | Foreign Host/Origin, wrong type and oversized body rejected. |
| Parser to modeled rule | Untrusted files and instructions, unsafe expressions, contradictory units. Enforce bounded typed grammar, source anchors and explicit approval. | Reject unknown operators, oversized and malformed imports. |
| Storage to report | Leaked source excerpts, stale approvals and cross-project references. Scope queries, snapshot digests and keep private content out of public evidence. | Replace input and verify old reports remain reproducible; attempt cross-project ID lookup. |
| Engine to user | Timeout mistaken for proof, unverified witness, incomplete trace. Surface unknown/unsupported outcomes and missing evidence. | Independent evaluator and negative tests required before integration. |
| Optional external AI | Accidental transmission or credential exposure. Explicit opt-in with authorized data only, no key in logs and no external calls from demo. | Keyless fixtures and failure-path checks. |

Retention, deletion and access rights for any pilot require customer agreement. Review third-party licensing and founder employment/IP obligations before publication.

