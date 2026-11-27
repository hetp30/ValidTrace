# User experience

Dashboard navigation leads to projects, revision review, change impact, test assurance and reports as each capability becomes available. The implemented foundation offers project creation and a clearly labeled analysis status. Persisted projects populate the dashboard.

| Journey | Screen behavior and recovery |
|---|---|
| Engineer imports | Show revision identifiers and source previews; errors identify a row or anchor and retain valid entries for correction. |
| QA reviews | Side-by-side old/new excerpts and editable proposed rule. Show units and domain. Edits reset approval. |
| Engineer inspects impact | Graph with table alternative, direct and inferred links, old/new decisions, exact counterexample and expected test outcome. |
| Reviewer records decision | Accept/reject with rationale, export reproducible evidence and rerun to compare coverage denominators. |

Use navy navigation, light canvas, teal actions and visible focus. Label status in text. At 390px stack controls and revision panels; support keyboard-only creation and review. Loading, empty, failed, unsupported and unavailable states each explain what the user can do next. [Actor journeys](understand/user-journeys.md)


### Screen layouts

| View | Primary work area | Secondary area and action |
|---|---|---|
| Import | Revision pair, file types and per-row feedback | Source preview, manual correction, continue to review |
| Rule review | Source excerpt beside proposed typed predicate | Domain, units and mapping confirmation; approve current digest |
| Change review | Baseline and revision with changed boundaries | Impact graph/table, filter explicit or inferred links |
| Test assurance | Existing cases and old/new decisions | Witness panel with exact input, fault IDs and disposition |
| Report | Run identity, assumptions and findings | Export, review suggested tests and rerun against new test-set digest |

At narrow widths, stack the primary area above the secondary panel in reading order. After a failed approval return focus to the first unresolved field. Announce analysis status changes and preserve exact rational values when formatting numeric output.
