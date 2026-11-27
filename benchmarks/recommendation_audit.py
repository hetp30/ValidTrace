"""Independent exhaustive cover check for the frozen one-variable benchmark."""
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
from time import perf_counter

from backend.mutations import assess
from backend.verification import reference, partitions, domain

def audit():
    started=perf_counter()
    fields={"x":{"type":"rational","min":"0","max":"10","unit":"synthetic"}}
    records=[]
    for case in json.loads(Path("benchmarks/frozen.json").read_text())["cases"]:
        rule=[case["new"],"x",str(case["k"]+case["delta"])]
        tests=[dict(input={"x":v},expected=reference(rule,{"x":v},fields)) for v in ("0","10")]
        data=assess(fields,rule,tests,"audit","symbolic")
        survivors=[m for m in data["mutants"] if m["status"]=="undetected"]
        axes=partitions(fields,[rule]+[m["expression"] for m in survivors],domain(fields))
        covers={}
        for x in axes[0]:
            row={"x":x}
            covered=frozenset(m["id"] for m in survivors if reference(m["expression"],row,fields)!=reference(rule,row,fields))
            if covered:covers.setdefault(covered,row)
        target={m["id"] for m in survivors}
        optimal=next(selection for size in range(len(covers)+1) for selection in combinations(covers,size) if set().union(*selection)==target)
        records.append(dict(case=case,selected=data["selections"],minimum=len(optimal),exact_example=[covers[k] for k in optimal]))
    print(json.dumps(dict(cases=records,selected=sum(len(r["selected"]) for r in records),minimum=sum(r["minimum"] for r in records),seconds=perf_counter()-started),indent=2))

if __name__=="__main__":
    audit()
