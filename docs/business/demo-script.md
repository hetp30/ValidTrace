# The 100% Validation Illusion

**Opening.** “All three example tests still match the revised temperature rule. Would those same tests tell us the upper limit changed?” Show the old 2–8 °C interval and revised 2–6 °C interval. Identify the source digests.

**Run.** Create a synthetic project, import VT-001 and inspect its two JSON files and CSV. Mark scripted approvals as synthetic. Choose old.json, new.json, tests.csv and exact partitions. Run the comparison live. Read the generated input and both decisions from the report. In the captured run the engine found 7 °C. The earlier revision accepted it and the new revision rejected it.

**Investigate.** Show the existing 2, 5 and 9 °C cases and why none distinguishes these revisions. Open recommended tests. Explain which modeled fault each exposes and why the reviewer must decide whether to execute it. Download the reviewable JSON with its source references.

**Transfer.** In VT-002 inspect the calibration and authorization conditions separately. In VT-003 show how role affects the permitted integer amount. Close by asking which recent change would fit the rule fragment and what evidence the customer's reviewer would require. Use only approved synthetic sources in the public demo.
