# Frozen benchmark replay

The original and replay both classified 32 synthetic, one-variable rational threshold cases correctly. There were 24 differences with independently checked witnesses, eight within-domain equivalents, zero false positives, zero false negatives and zero inconclusives. Invalid and unsupported cases are exercised separately in the regression suite. The frozen set contains none. Eight original test suites already discriminated revisions.

| Measure | Existing suite | After recommendations |
|---|---:|---:|
| Modeled mutations detected | 32/96 | 96/96 |
| Held-out faults detected | 0/32 | 24/32 |
| Additional tests across separate cases | 0 | 56 |

Replay duration was 0.0295 seconds versus 0.0398 in the historical record. Timing is a local observation. The held-out fault checks each target a singleton value and still miss eight cases. This replay uses the original frozen inputs and previously revealed outcomes. It provides reproducibility evidence.

The audit partitions across the revised rule and all surviving modeled mutants, groups inputs by the survivors they detect, and enumerates subsets to cover each case. The sum of the 32 per-case optima is 56. The deterministic greedy selection also used 56. Zero tests can be removed at equal modeled detection under these conditions. No selector change or tuning against the revealed faults was warranted. Per-case inputs and kills are in the [audit](../codex-evidence/04-test/recommendation-audit.json). The result provides no estimate of field defect rates or customer hours saved.

[Original](../benchmarks/results.json) · [Replay](../codex-evidence/04-test/benchmark-replay.json) · [Three application reports](../codex-evidence/04-test/flagship.json)
