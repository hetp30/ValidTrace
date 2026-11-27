# Architecture and data contracts

The [accepted portable release architecture](adr/0002-portable-release.md) takes precedence over the original target-stack design below. The current service exposes the portable backend list through health and executes comparisons under project-scoped workspace actions.

The target client is Next.js/TypeScript. A local FastAPI service owns SQLite, import validation and run orchestration. The foundation uses a static browser client and a standard-library loopback transport for executable development checks. Both transports share storage behavior. A solver is optional for project management.

## Persistence

Project(id PK, name, created_at) is implemented. Planned tables below use project-scoped foreign keys. Apply each revision, approval invalidation and run snapshot in a single transaction. Documents and completed runs are immutable.

| Table | Fields and relations |
|---|---|
| Document, Anchor | Project, revision, content SHA-256, media type; document FK, page or row/path, excerpt |
| RequirementRevision, Approval | Project, stable ID, version, anchor FK, rule/domain JSON, digest; reviewer decision, time, approved digest |
| Link, TestCase | Project, source/target revision IDs, kind and reviewer disposition; test ID, typed inputs, expected Boolean, requirement refs |
| AnalysisRun, Finding | Compared revision IDs, approved input digests, engine version, timeout, result; run FK, status, exact witness, supporting anchors |
| SuggestedTest | Run FK, inputs, expected decision, modeled fault IDs, reviewer disposition and reason |

## HTTP API

Foundation implements GET /api/health, GET /api/projects, POST /api/projects with JSON object containing name, and POST /api/analysis. Project names must be trimmed strings of 1–100 characters. Creation returns 201 and the persisted record. Invalid input returns 422. Analysis returns 503 with an explicit availability status until the engine is integrated.

Planned project-scoped endpoints: POST revisions/import returns import diagnostics and anchors; POST revisions/{id}/approve requires reviewed digest; POST runs accepts approved revision pair and immutable test-set ID; GET runs/{id} returns categorized evidence; POST suggestions/{id}/decision records acceptance or rejection; GET runs/{id}/report returns JSON, CSV or printable HTML. Scope every lookup by project. Use 404 for absent resources, 409 for stale approvals and 422 for invalid models. Unknown reasoning outcomes are successful run records with inconclusive status.

## Mathematical contract (unverified)

Use typed Boolean, enum and bounded numeric fields. Encode decimal strings as exact fractions. Validate the domain before XOR comparison. Independently evaluate both rules and domain on any returned witness. Distinguish SAT, domain-scoped UNSAT, invalid, unsupported and inconclusive. Count killed / known non-equivalent mutants with N/A for zero denominator. Unverified solver work cannot produce a completed analysis.


### Proposed bounded rule format

A field declaration names a Boolean, finite enum, bounded integer or rational decimal with explicit units. A rule node is exactly one comparison (field, operator, typed literal), all/any with nonempty child lists, or not with one child. Reject duplicate declarations, unknown fields, extra keys, implicit casts, NaN, invalid units and arbitrary code. For decimal inputs require decimal text and persist the canonical numerator/denominator pair. Compare only reviewer-approved fields and a reviewed common domain. Record invalid domains before the difference check. Initial engineering budgets for validation in Build are 32 fields, depth 12, 256 nodes and 1 second per solver call. Treat over-budget work as explicit unsupported/inconclusive outcomes. Benchmark before changing these proposed limits.

### Planned analysis response

Each run identifies project, revision digests, approval digests, domain, engine version, budget and status. A difference includes the exact input, independently evaluated old/new outcomes and both anchors. Equivalent is meaningful only within the approved domain. An inconclusive response includes the reason and unresolved items. Evidence fields reference the persisted run snapshot. User edits produce a new revision with a new approval requirement.
