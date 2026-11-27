# Problem and product boundary

**Observed**. Public guidance discusses reliable records and risk-based controls. Vendors already offer digital traceability, impact analysis and testing workflows. See [source ledger](source-ledger.md).

**Hypothesis**. A validation engineer deciding what to retest after a requirement revision may know which scripts are linked but still lack evidence that those scripts exercise changed behavior. The first target is a validation services delivery team. The engineer prepares the analysis, a QA reviewer adjudicates its value, the system owner controls material, and the delivery lead or QA/CSV head may sponsor purchase. Validate these roles through discovery.

**Product**. Compare two baseline revisions via approved IDs and anchors. Show changed behavior separately from direct and indirect linked impact, then compare existing tests against the approved shared domain and a bounded set of modeled faults. Produce exact candidate cases and rationale for review. Approvals, revision digests and run provenance allow a reviewer to reproduce the evidence. Source systems remain read-only. No Git hosting or merge features, production test execution, QMS replacement or regulatory certification.

**Internal demo checks**. Each synthetic scenario has independently enumerated test outcomes and a witness when the expected rules differ. A later demo must surface input, old/new decisions, expected-result status and missing evidence separately, with a rerun after an accepted test. Judge evidence should show a linked suite with a gap, an explained exact witness and actual before/after outcomes. Organizer rubric and deadlines are pending written verification.

## Provisional judging evidence

Use this as an internal evidence plan until the organizer packet is available.

| Theme | Evidence to show |
|---|---|
| Problem relevance | Domain sources, scoped buyer hypothesis and documented discovery limits. |
| Technical depth | Exact witness and honest unsupported/unknown cases after feasibility and build. |
| Working demonstration | Source-linked walkthrough from import through rerun and export, with reproducible setup after Ship. |
| Validation | Independently expected outcomes, baseline comparison and failure disclosure after Test. |
| Authentic Codex usage | Session evidence tied to actual artifacts, commands and verified local history when available. |
