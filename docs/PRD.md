# ValidTrace product requirements

The decision is which tests to revisit after an approved requirement changes. The first user is a validation engineer working with a QA reviewer at a services provider. The product reads source artifacts, keeps its own revision history and returns reviewable evidence.

| User story | Acceptance check for the MVP |
|---|---|
| Engineer imports two revisions and a test set | Structured JSON/CSV provides immutable digests and per-record anchors. Duplicate IDs or malformed rows receive visible errors. |
| Reviewer resolves a mapping | Require stable IDs or explicit approval, matching field meanings, units and a shared satisfiable domain. An edit invalidates approval and dependent results. |
| Engineer investigates impact | Show old/new behavior, direct links and approved inferred links separately. Mark unresolved dependencies explicitly. |
| QA evaluates adequacy | Display test inputs, expected outputs, old/new decisions, bounded fault set and unresolved counts. An incorrect expectation earns no mutant kill. |
| Reviewer accepts a test | Save decision, reason, source and exact witness. Rerun under a new run ID. Historical reports retain prior digests. |
| Delivery lead evaluates a pilot | Compare accepted useful cases and total review effort against the existing workflow. Include formalization and extra execution. |

Structured imports and keyless synthetic fixtures take priority. Reliable template parsing is conditional. Production control, e-signatures, multi-tenancy, broad document understanding and billing are excluded. Solver performance and correctness remain experimental pending execution.

## Commercial sequence

Interview five practitioners and two purchasing stakeholders using the [discovery guide](understand/customer-discovery.md). Confirm authority and use one authorized package offline with pre-agreed success criteria. Compare effort, accepted findings, false positives and integration cost. Record willingness to repeat and paid conversion separately. Test reusable templates with a second independent customer before pursuing annual licensing. Pricing and IP decisions remain hypotheses or founder decisions. [Pilot assumptions](understand/business-hypotheses.md)

