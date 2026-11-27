# Pharmaceutical validation context

| Term | Use in this project |
|---|---|
| CGMP | Current good manufacturing practice. 21 CFR 211.68 is a US regulation on automatic, mechanical and electronic equipment within its scope. |
| GxP | Umbrella shorthand for applicable good practice regimes. Applicability depends on intended use and jurisdiction. |
| CSV | Computerized system validation. Here it describes a target workflow and stakeholder role. File format CSV means comma-separated values. |
| QA | Quality assurance. A proposed reviewer/approver role, subject to customer process. |
| URS and RTM | User requirements specification and requirements traceability matrix. A traced requirement may still lack a test that exercises its changed behavior. |
| IQ/OQ/PQ | Installation, operational and performance qualification. Example document categories, with no requirement that ValidTrace reproduce or approve them. |
| Batch disposition | A regulated decision outside product scope. Synthetic accept/reject outputs describe only a modeled predicate. |

FDA's December 2018 final industry guidance addresses reliable, accurate drug CGMP data and risk-based strategies. WHO TRS 1033 Annex 4 is guidance. ISPE GAMP is industry good practice. These materials motivate a reviewable workflow, with no prescription of SMT/mutation testing or ValidTrace qualification. Treat legal applicability, electronic records/signatures and required validation of tool use as customer-specific open questions. See [source ledger](source-ledger.md).

**Proposed workflow to validate**. Receive approved old/new requirements and existing test cases, confirm what changed, map source and dependent requirements/tests, review expected behavior and units, assess retest evidence, route proposed cases to QA, and hand approved cases to the established execution process. Existing approvals and execution evidence remain in the customer's established process. Reviewers must be able to reject a modeled rule and identify missing anchors, assumptions or incompatible revisions.
