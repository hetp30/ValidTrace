# Three minutes with ValidTrace

| Time | Show and say |
|---|---|
| 0:00–0:25 | Open the VT-001 project. “A validation engineer revised an upper temperature limit. All three existing tests still pass. Which test proves that anything changed?” |
| 0:25–0:55 | Open old.json and new.json. Point to the source IDs, Celsius domain and upper limit changing from 8 to 6. Show the reviewed test source and exact-partition backend. Explain that today's approvals are synthetic demonstration actions. |
| 0:55–1:25 | Run the comparison or inspect the persisted report. Read the generated witness. At 7 °C the old rule accepts and the new rule rejects. Show the three existing cases at 2, 5 and 9 °C. None exercises the changed region. |
| 1:25–1:55 | Show the mutation table. Six of nine modeled faults were already detected. Three additional test inputs have expected decisions and fault IDs. Open source references, then download the report. A later source change stales the assessment and preserves its history. |
| 1:55–2:20 | Explain exact arithmetic. Literal thresholds split each numeric domain into regions with constant truth. The reference evaluator checks both decisions on the generated input. Finite enumeration handles bounded transactions. |
| 2:20–2:40 | Show the frozen benchmark. The 56 additional tests raised modeled detection from 32/96 to 96/96. Held-out detection reached 24/32. Eight held-out faults escaped. |
| 2:40–3:00 | Open the eight-stage Codex evidence index. Close with the proposed offline pilot for a validation delivery team. Ask whether the additional accepted tests justify formalization and review time. Customer demand and regulated deployment remain unverified. |
