# ValidTrace — sequential Codex execution playbook

Working workshop date: 21 Nov 2026 (organizer confirmation pending). Planning baseline: 25 Nov 2026. Internal submission: 19 Dec 2026. 21 Dec is an unverified planning assumption. Confirm the deadline, time zone and submission terms against the organizer's written instructions. If starting later, compress optional work, not verification. This kit is a specification and prompts, not a working application.

## How to operate
1. Create a new Git repository in your own development folder (never an employer repository). Copy `AGENTS.md` to root; copy `PROJECT_SPEC.md` to `docs/PROJECT_SPEC.md` and this playbook to `docs/CODEX_PLAYBOOK.md`. Keep the root open in Codex. If the repo exists, do not reinitialize or overwrite work; merge the instructions after review.
2. Use one prompt below per session, in numerical order. For long tasks, split into smaller tasks under the same milestone. Each step ends with a stop-and-review gate, not an instruction to auto-run all subsequent steps.
3. Select a model actually available in your interface; use medium for routine work, high for solver correctness/security, low for straightforward documentation. These are suggestions, not required settings; record actual selection and why. Escalate after a specific failure. Runtime AI is separate from Codex subscription.
4. At each gate inspect `git status`, `git diff`, outputs and test results. Codex runs routine checks and authorized local commits. Record actual model and effort only when verified, with founder confirmation where needed. Do not push until you have reviewed public content, license, employer policies and contest terms. Use a branch and meaningful PR for major changes where useful.
5. If a gate fails, paste the repair prompt at the end; do not continue until resolved or explicitly descoped with evidence.

## Calendar and prompt index
| Date (2026) | Prompt | Official stage | Suggested effort |
|---|---|---|---|
| Nov 25–26 | 01 Understand | Understand | Medium |
| Nov 27 | 02 feasibility spike | Understand | High |
| Nov 28–29 | 03 plan / architecture | Plan | High |
| Nov 30 | 04 scaffold | Build | Medium |
| Dec 1–3 | 05 mathematical core | Build | High |
| Dec 4–5 | 06 mutations and optimizer | Build | High |
| Dec 6 | 07 import and review | Build | Medium/high |
| Dec 7 | 08 backend integration | Build | Medium |
| Dec 8–9 | 09 UX and demo | Build | Medium/high |
| Dec 10–12 | 10 evaluation | Test | High |
| Dec 13–14 | 11 audit and review | Review | High |
| Dec 15 | 12 docs and business | Document | Low/medium |
| Dec 16 | 13 ship | Ship | Medium |
| Dec 17 | 14 automate | Automate | Medium |
| Dec 18–19 | 15 submission audit | All eight | Medium |

Test and evidence collection begin at prompt 01; CI can be added early and improved at prompt 14. User interviews occur in parallel from day one. Do not claim completed stages before they really occur.

## Common completion contract (apply to every prompt)
Read AGENTS.md, docs/PROJECT_SPEC.md and relevant current files. Implement only the named milestone. If a predecessor is missing, report the gap rather than pretending it exists. Update docs/PLAN.md with status and actual checks, record a sanitized evidence entry in codex-evidence/<official-stage>/, and finish with changed files, commands run and outcomes, limitations, and a proposed Git commit. Do not fill actual model/effort unless verified by the interface or supplied by founder. Do not push, deploy publicly, send messages, spend money or start another milestone without explicit authorization. Tests must fail when expected behavior is broken. Keep all existing passing checks passing. No fake data presented as real.

## Prompt 01 — Understand: establish problem and evidence (Nov 25–26)
Copy this prompt:

```text
Execute milestone 01 of docs/CODEX_PLAYBOOK.md under AGENTS.md and docs/PROJECT_SPEC.md. Stage: Understand. Do not implement production software yet.
Create docs/PLAN.md (initial milestone tracker), docs/understand/problem.md, domain.md, competitors.md, customer-discovery.md, risks.md and source-ledger.md. Create evidence folders using exactly Understand, Plan, Build, Test, Review, Document, Ship, Automate (numbered lowercase folder names are fine). Add an evidence template and model-usage.csv with headers only. Research official FDA data integrity guidance and 21 CFR 211.68, WHO data integrity guidance, ISPE interface/change validation resources, NIST specification-based test adequacy research, MoMuT, ValGenesis, Qualitum and Kneat. If browsing is unavailable, use a pending-verification ledger; do not invent sources or competitor gaps. For each source record URL, access date if actually accessed, claim, and what it does not establish. Separate domain requirements from product hypotheses. Map a validation engineer's workflow and actual buyer (CSV/QA lead or validation services delivery lead). Define three synthetic scenarios VT-001 to VT-003 from spec, measurable success criteria, and a narrowly scoped pilot offer. Write five neutral interview questions and a brief outreach draft; do not contact anyone. Document licensing, employer IP, confidentiality and actual deadline checks as founder actions. No claims of uniqueness or guaranteed compliance. Stop after docs and evidence scaffolding; follow completion contract.
```
Gate: source ledger separates verified from pending; target user, problem, assumptions and baseline examples are understandable. Founder personally verifies sources and contacts experts independently.

## Prompt 02 — Understand: prove feasibility (Nov 27)
```text
Implement a disposable, isolated proof of feasibility in experiments/solver_spike/ using Python and Z3. Stage: Understand. Use the synthetic VT-001 scenario and exact rational values. Given two Boolean rules O,N and common domain D, compute D AND XOR(O,N), return a genuine solver witness, verify that witness independently, and show that original tests 2,5,9 cannot distinguish versions. Do not hardcode 7 as the answer; any exact valid witness is acceptable. Demonstrate equivalent rules (UNSAT only within D), unsatisfiable domain (invalid), and unsupported/unknown handling. Include tests with independently computed expected results. Run them and record actual outputs. Make no UI or product infrastructure changes. Document whether the technique is feasible and its limitations. If solver installation fails, diagnose and document; don't fabricate output. Follow completion contract.
```
Gate: verified solver-generated witness, original tests indistinguishable, equivalent rule and invalid-domain behavior tested. If unsuccessful, resolve before building UI.

## Prompt 03 — Plan: freeze product and engineering design (Nov 28–29)
```text
Stage: Plan. Inspect the research and spike. Turn docs/PROJECT_SPEC.md into explicit acceptance criteria without expanding scope. Create docs/PRD.md, ARCHITECTURE.md, UX.md, SECURITY.md, TEST_PLAN.md and ADRs for architecture choices. Specify the safe typed rule DSL, domain/units/version semantics, approved source links, evidence schema, API contract, persistence and user flows. Distinguish changed behavior, surviving model mutants and actual software defects. Describe unsupported cases and timeout/unknown states. Choose compatible dependencies after checking official docs or local tooling; pin them later. Use SQLite for the solo MVP unless a documented requirement justifies PostgreSQL. Define sample-only public demo versus private local deployment. Create a prioritized dependency graph of tasks and exact validation commands per milestone; defer multi-tenancy, paid billing and full platform replacement. Design the desktop/mobile layout using the visual direction in the spec. Update docs/PLAN.md and record actual decisions. Do not build the app yet. Follow completion contract.
```
Gate: reviewed PRD with scope, API/schema, UI wireframes, threat model and acceptance tests; no hidden technical prerequisites.

## Prompt 04 — Build: foundation (Nov 30)
```text
Stage: Build. Implement the minimal repository foundation according to approved plan: FastAPI backend, Next.js TypeScript frontend, SQLite persistence interface, typed configuration, pinned dependency manifests and lockfiles, .gitignore, .env.example without secrets, initial Docker Compose and local commands. Add a real health endpoint, accessible frontend shell and connectivity indicator, test scaffolding, format/lint/typecheck commands and a smoke test. Bind local services safely; no external data or runtime API dependency by default. Run install/build/health checks and verify the frontend reaches the backend. Document exact Windows-friendly and Docker setup. Avoid placeholder features pretending to work. Follow completion contract.
```
Gate: both services boot, health works, tests/build pass or blockers explicitly documented.

## Prompt 05 — Build: deterministic mathematical core (Dec 1–3)
```text
Stage: Build. Implement the production rule engine from the approved DSL: strict typed schema, bounded input domains, exact rational decimals, validation, an independent evaluator and Z3 compiler. Add domain satisfiability checks, old/new semantic diff with SAT/UNSAT/UNKNOWN and invalid states, verified witnesses, existing test assessment and expected-result mismatches. Model inputs must be approved and share a reviewed domain; no silent unit conversion or field intersection. Reject out-of-domain inputs and unknown operators; no eval/exec. Bound solver time and resource use, preserve exact witness values (render decimals or fractions clearly). Separate unsupported from invalid and inconclusive. Add unit/property tests comparing compiler to independent evaluator on bounded examples and boundary cases, including VT-001 and VT-002. Run tests. No LLM or UI in this module. Follow completion contract.
```
Gate: VT-001 witness is valid, equivalence and unknown are honest, independent tests verify semantics; no input execution.

## Prompt 06 — Build: fault adequacy and test optimization (Dec 4–5)
```text
Stage: Build. Extend the engine with bounded specification mutation operators (threshold shift, comparator boundary, dropped condition, AND/OR, permission inversion where meaningful). Validate mutants against the approved domain; dedupe canonical forms, detect equivalent mutants with solver, classify unknown separately. A test kills a mutant only when its valid input produces a different output from the approved model; flag erroneous expected outputs rather than crediting invalid tests. Compute transparent killed/survived/equivalent/inconclusive counts and mutation score using known non-equivalent denominator, N/A when zero. For surviving mutants generate verified witnesses, rank and dedupe candidates, then use deterministic greedy set cover to select a compact set of tests (do not call it globally optimal). Record per-test fault coverage and rationale. Include deterministic regression tests and comparison with naive boundary tests; cap number of mutants, candidate tests and solver budget. Run and publish actual local results. Follow completion contract.
```
Gate: selected tests kill reported mutants when evaluated independently; denominator correct; no fabricated proof of complete coverage.

## Prompt 07 — Build: document intelligence and human review (Dec 6)
```text
Stage: Build. Implement safe structured JSON/CSV imports first; then simple text PDF/DOCX and XLSX template support if feasible within scope. Store immutable content digests and exact source anchors. Provide import templates and editable proposed rule records with explicit approval, approval invalidation on edit and unsupported status. Require stable IDs or reviewer-approved mappings for version comparisons. Add optional LLM adapter only if time permits: constrained schema output, untrusted-document handling, source-anchor validation, no tools, key from server env, explicit user opt-in and deterministic fallback. Do not use a paid API by default. Never silently infer thresholds, units, missing inputs or approve generated rules. Restrict file size/count/type and parsing resources, reject archives/macros/unsafe links where appropriate, do not retain arbitrary uploaded content in public demo. Test malformed inputs, duplicate IDs, missing columns, prompt injection text and unsupported logic. Follow completion contract.
```
Gate: structured fixtures import and can be approved without API key; parsing failures are visible. Defer broad unstructured support if needed.

## Prompt 08 — Build: workflow API and evidence persistence (Dec 7)
```text
Stage: Build. Wire the backend into a real end-to-end workflow. Implement project/revision creation, import, review/approval, explicit and inferred dependency links (separate approval), change analysis, test analysis, suggested-test review and report export. Persist run metadata, rule/version digests, actual counts, witness and source references; ensure revisions invalidate stale approvals/results and prior reports remain historically reproducible. Use a bounded graph traversal with cycle handling. Provide structured errors and restrict local workspace access; public demo only sample fixtures, no private uploads. Add integration tests using temporary DBs covering import -> approve -> analyze -> report -> add test -> rerun, plus stale revision and cross-project ID misuse. Include health and configuration checks. Follow completion contract.
```
Gate: real API executes whole workflow and persists evidence; no mock success responses.

## Prompt 09 — Build: complete UI and product demo (Dec 8–9)
```text
Stage: Build. Implement the approved UX in docs/UX.md using real API data. Design: navy navigation, light canvas, teal accent, calm enterprise typography, high-contrast statuses with labels; no generic marketing filler, fake numbers or fake customer logos. Required views: overview/demo launch, project import wizard, source-linked rule review, side-by-side version diff, accessible dependency graph plus table, analysis results, counterexample detail panel, suggested test review, report/export, help/limitations. Use VT-001 as the default guided demo and expose VT-002/003. Distinguish conventional traceability from simulated fault coverage and show denominators/inconclusive results. Use real loading, empty, error and unsupported states. All controls work or explain unavailability. Make navigation keyboard-friendly and mobile responsive. Add Playwright flow: load sample, approve model, analyze, inspect witness, add proposed test, rerun, export report. Test at desktop and 390px; capture actual screenshots if browser available. Fix broken workflows before polishing. Follow completion contract.
```
Gate: founder can run the demo in browser without a key; values reflect engine outputs; screenshots are authentic.

## Prompt 10 — Test: independent benchmark (Dec 10–12)
```text
Stage: Test. Build a reproducible synthetic evaluation with independently specified expected outcomes, not merely mutants generated by the same algorithm. Create development fixtures and a separate held-out set (founder freezes before tuning; if already seen, disclose). Include numeric boundaries, boolean combinations, equivalent changes, domain changes, invalid inputs, unsupported rules, unknown solver responses and missing trace links. Compare naive boundary/traceability baseline, existing tests and generated tests against the same held-out fault set. Where possible use independently coded reference behaviors. Report detection rate, misses, unnecessary flags, test count, latency, denominator and known limitations; distinguish synthetic benchmark from field results. Run unit, integration, property, UI and clean-build checks. Save raw machine-readable outputs, exact command, dependency version, commit and benchmark report. Fix bugs on development fixtures; do not repeatedly tune on holdout or suppress failing cases. Follow completion contract.
```
Gate: real reproducible metrics, documented failures, end-to-end test and clean build. Target 3 realistic demo scenarios and 30–100 independent cases as time allows; quality over quantity. No guaranteed percentage.

## Prompt 11 — Review: security, mathematical correctness and code quality (Dec 13–14)
```text
Stage: Review. Review current code with findings first, prioritized by severity and file/line. Independently challenge solver semantics, false assurance, domains/units, mutation denominators, unsupported/timeout handling, approval invalidation, source anchors, stale reports, data separation, input limits, injection, secrets, dependencies, unsafe Docker settings and UI accessibility. Check the implementation against PRD and threat model. Write docs/reviews/ with findings and remediation status. Fix critical/high issues with regression tests in reviewable changes, run full verification again. Never weaken tests or hide failures. If GitHub Codex review is enabled and founder approves, use actual PR review and preserve response/link; otherwise record genuine local Codex review, not a fabricated PR. Follow completion contract.
```
Gate: no unresolved critical correctness or security problems; documented residual risk and review evidence.

## Prompt 12 — Document: launch and sales material (Dec 15)
```text
Stage: Document. Create or update README with precise positioning, screenshots from actual product, setup, demo walkthrough, architecture, tested commands, real benchmark results and limits. Write user guide, API/DSL reference, security and data handling, troubleshooting, product roadmap and evidence index. Prepare business/one-page-pitch.md, business/pilot-proposal.md, business/discovery-script.md and business/pricing-hypotheses.md. Target QA/CSV teams and validation consultants; pilot on one authorized validation package, offline, with human review, scoped success metrics and proposed ₹25k–50k pricing. State that commercial demand and competitor superiority are unverified. No invented testimonials, ROI, compliance certification or buyer claims. Document public-source licensing and IP decisions still awaiting founder approval; do not select an irreversible license unilaterally. Evidence pack should link actual sessions and commits, never invent models or results. Test instructions by executing them where practical. Follow completion contract.
```
Gate: a new user understands product and can run it; commercial pitch matches real features; evidence references real artifacts.

## Prompt 13 — Ship: runnable release (Dec 16)
```text
Stage: Ship. Prepare a fresh-clone runnable release with reproducible Docker Compose, pinned deps, seed demo data, environment sample and clear Windows/Linux startup and cleanup instructions. Verify in a fresh directory or isolated container, including demo import, analysis, report and keyless operation. Make a release checklist and draft release notes. Optional hosted demo only if founder authorizes provider/account/cost and it is sample-only, read-only or isolated, rate-limited and safe; never deploy an unrestricted private document uploader. No secrets or real customer data. Record actual build and run commands. Prepare Git tag/release commands, but do not push/tag publicly without approval. Follow completion contract.
```
Gate: fresh clone works; public release link or runnable repo instructions can be checked by judge after founder publishes.

## Prompt 14 — Automate: real repeatable workflows (Dec 17)
```text
Stage: Automate. Implement or improve GitHub Actions workflows for backend tests, frontend lint/typecheck/build, integration smoke and reproducible benchmark, with minimal permissions, pinned/verified dependencies and no secrets in logs. Add artifact outputs for test reports, benchmark JSON and optionally screenshots. Test scripts locally; validate workflow YAML. Add one focused repo-local Codex skill for repeatable benchmark or release verification following current official skill instructions if supported, and demonstrate actual invocation; skip optional skill if not available rather than fake it. Optionally add scheduled CI only for a real regression purpose and founder approval. Update docs automation instructions and evidence pack. Distinguish locally tested workflow from actual remote CI run. Follow completion contract.
```
Gate: verified local automation, real remote workflow run if founder pushes, evidence of reusable skill if used.

## Prompt 15 — Final submission and founder handoff (Dec 18–19)
```text
Stage: cross-stage final audit. Obtain and cite the organizer's written requirements. Verify this provisional checklist against them: new solo project, eight stages Understand/Plan/Build/Test/Review/Document/Ship/Automate, public GitHub source/history/AGENTS.md/tests, Codex Evidence Pack, live URL or runnable release, no confidential code/data/credentials. Verify each using real artifacts; mark missing as blocked. Map evidence to the verified rubric. Treat the working 30/25/20/15/10 split as provisional until confirmed. Check actual model/effort entries with founder, remove placeholders from submission or mark unknown. Verify secrets and data exclusions, run final checks, prepare a 2–3 minute demo script and a one-page pitch; distinguish benchmark numbers from forecasts. Create docs/SUBMISSION_CHECKLIST.md with required form fields and draft answers; leave external links blank until verified. Do not submit form, publish repo or contact customers yourself. Founder confirms contest IP/license, employer obligations and official closing time before publication. Follow completion contract.
```
Gate: founder verifies all links logged out, release instructions on clean environment, authentic evidence and correct workshop date; submit manually by internal date.

## Repair prompt (use whenever a gate fails)
```text
Do not start the next milestone. Reproduce the actual failure below in the smallest reliable case, identify root cause, add a regression test that fails before the fix, implement the smallest correct fix, rerun relevant checks plus affected integration tests. Preserve evidence of original failure and repair. Do not remove assertions or broaden permissions to make checks pass. Report what remains blocked, and update the current milestone evidence. Failure/output: [paste actual output].
```

## Continuation prompt (use after a context reset)
```text
Read AGENTS.md, docs/PROJECT_SPEC.md, docs/PLAN.md and the latest relevant evidence entry. Inspect git status and current changes. Tell me the last verified milestone, unresolved blockers and the exact next numbered prompt in docs/CODEX_PLAYBOOK.md. Do not modify files yet or assume a stage is complete based on a plan alone.
```

## Evidence template (fill with observed facts)
```markdown
# VT-session-___
- Date/time (actual):
- Official lifecycle stage:
- Milestone and task:
- Actual model / reasoning effort (founder confirms):
- Why chosen, and escalation if any:
- Codex capability actually used:
- Sanitized prompt or reference:
- Output / changed files:
- Commands and actual results:
- Human decisions, corrections and rejected suggestions:
- Remaining risks or failed checks:
- Commit/PR reference (after commit; do not fabricate):
```
Evidence can be in the same public repository if sanitized, or linked as a separately accessible pack. No private transcripts, keys or customer data.

## Parallel founder business track (not Codex impersonation)
During Understand: contact 5 validation engineers and 2 decision-makers; ask how they assess regression test adequacy after changes, existing tools, recent examples, what would warrant a pilot, and data constraints. Record consented non-confidential findings privately; publish only sanitized aggregate findings if permitted. During Build: demo mathematical counterexample and collect feedback. During Test/Review: compare review time including formalization effort and additional test execution, accepted useful gaps, false positives and adoption friction. After Ship: propose one paid, offline evaluation; if price rejected, test smaller scope/pay-per-project; if repeated lack of need, reassess positioning, not endlessly discount. Retain IP where allowed; no promises of sales or certification.

## References for founder and Codex
- FDA data integrity guidance: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers
- NIST specification-based coverage: https://www.nist.gov/publications/specification-based-coverage-metric-evaluate-test-sets
- MoMuT: https://momut.org/technology/
- OpenAI iterative Codex workflows: https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex
- OpenAI long-horizon tasks: https://developers.openai.com/blog/run-long-horizon-tasks-with-codex
- OpenAI review rules: https://developers.openai.com/blog/custom-code-review-rules-for-codex
These are research starting points. The OpenAI workflow articles are general guidance and do not establish challenge rules. The references do not establish demand or uniqueness. Verify current details and terms before relying on them.
