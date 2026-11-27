# Synthetic scenarios and manual oracle

A = accept; R = reject. All existing expectations match both revisions. The “defect” columns are deliberately seeded deviations from the revised model. Cases are proposed for review before any execution against an authorized system. Every row is synthetic.

## VT-001 — Temperature requirement revision

**Original:** accept iff 2 <= t <= 8. **Revised:** accept iff 2 <= t <= 6. **Domain:** exact rational Celsius value t in [0,10]. **Hypothetical defect:** stale upper bound of 8.

| Case | t | Old | Revised | Defect | Status |
|---|---:|---|---|---|---|
| T1 | 2 | A | A | A | Existing A |
| T2 | 5 | A | A | A | Existing A |
| T3 | 9 | R | R | R | Existing R |
| T4 | 7 | A | R | A | Missing, witness |
| T5 | 6 | A | A | A | Missing, exact revised boundary |
| T6 | 8 | A | R | A | Missing, last exact value accepted by old rule |

**Manual verification:** the new interval is contained in the old one. Their set difference is (6,8], which contains 7 and 8 and excludes 6. The three existing inputs detect neither the revision nor the stale threshold. Comparing a revision to itself yields no witness over the same nonempty domain. An empty shared domain is invalid. Assume stable units and no measurement tolerance, time or process-state behavior. This is an instructional rule.

## VT-002 — Calibration and authorization

**Original (synthetic extension):** accept iff measurement >= 95 AND calibration_valid. **Revised (spec):** accept iff measurement >= 95 AND calibration_valid AND authorized. **Domain:** exact rational synthetic measurement m in [0,100] measured in fixture units; c = calibration_valid and a = authorized, each Boolean. **Hypothetical defects:** omit calibration (M1) or omit authorization (M2).

| Case | (m,c,a) | Old | Revised | M1 | M2 | Status |
|---|---|---|---|---|---|---|
| C1 | (95,true,true) | A | A | A | A | Existing A |
| C2 | (94,true,true) | R | R | R | R | Existing R |
| C3 | (95,false,true) | R | R | A | R | Missing, M1 witness |
| C4 | (95,true,false) | A | R | R | A | Missing, revision and M2 witness |
| C5 | (95,false,false) | R | R | R | R | Optional interaction control |

**Manual verification:** satisfying the measurement term and setting only calibration false leaves M1's remaining terms true. Setting only authorization false makes the old and M2 conditions true while the revised conjunction is false. Both-negative C5 alone kills neither mutant. The full revision difference is m >= 95, c=true, a=false within the fixed domain. No actual calibration policy, authorizations or batch disposition are modeled.

## VT-003 — Transaction amount and role authorization

**Original (synthetic concretization):** accept iff amount <= 1000 and role is operator or supervisor. **Revised:** accept iff (operator AND amount <= 500) OR (supervisor AND amount <= 1000). **Domain:** integer synthetic credits in [0,2000]; role in {operator, supervisor, viewer}. **Hypothetical defect:** use strict < 1000 for supervisors, otherwise retain revised behavior.

| Case | (amount,role) | Old | Revised | Defect | Status |
|---|---|---|---|---|---|
| A1 | (400,operator) | A | A | A | Existing A |
| A2 | (750,supervisor) | A | A | A | Existing A |
| A3 | (1200,supervisor) | R | R | R | Existing R |
| A4 | (100,viewer) | R | R | R | Existing R |
| A5 | (501,operator) | A | R | R | Missing, revision witness |
| A6 | (500,operator) | A | A | A | Missing, inclusive operator boundary |
| A7 | (1000,supervisor) | A | A | R | Missing, modeled defect witness |

**Manual verification:** the only old/new differences are operator transactions from 501 through 1000 inclusive. The seeded comparator change differs from the revision only at supervisor amount 1000. A5 detects the revision without killing the modeled defect; A7 kills the modeled defect without distinguishing revisions. Assume a single role, no currency conversions or approvals over time. No claim about financial policy or compliance. The role/amount details instantiate the approved cross-industry scenario.

**Day 1 success criteria (manual):** all listed expected outcomes agree with rule evaluation; no existing test distinguishes any revision pair; every specified witness checks inside the domain and separates its stated pair. Solver reproduction, test execution and coverage metrics remain future work.
