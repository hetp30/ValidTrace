"""Run as python -m benchmarks.run from the project root."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

from backend.verification import compare
from backend.mutations import assess

ROOT=Path(__file__).parent
data=(ROOT/"frozen.json").read_bytes()
digest=sha256(data).hexdigest()
assert digest=="57999f83d6f619f1205341c963ca22cc95bd34797deee67925fac51515e5110b"
fields={"x":dict(type="rational",min="0",max="10",unit="synthetic")}
totals=dict(cases=0,fp=0,fn=0,valid_witnesses=0,differences=0,equivalent=0,existing_discriminates=0,
            holdout_before=0,holdout_after=0,additional=0,detected_before=0,detected_after=0,denominator=0)
start=perf_counter()
def oracle(op,x,k):
    if op=="lt":return x<k
    if op=="le":return x<=k
    return x>k
for case in json.loads(data)["cases"]:
    k=case["k"]
    j=k+case["delta"]
    old=[case["old"],"x",str(k)]
    new=[case["new"],"x",str(j)]
    tests=[dict(input={"x":str(x)},expected=oracle(new[0],x,j)) for x in (0,10)]
    result=compare(fields,old,new,tests,"symbolic")
    assert result["status"] in ("verified_difference","equivalent_within_partitions")
    diff=result["status"]=="verified_difference"
    totals["cases"]+=1
    totals["differences"]+=diff
    totals["equivalent"]+=not diff
    totals["fp"]+=diff and not case["changed"]
    totals["fn"]+=not diff and case["changed"]
    if diff:
        x=Fraction(result["witness"]["input"]["x"])
        totals["valid_witnesses"]+=0<=x<=10 and oracle(old[0],x,k)!=oracle(new[0],x,j)
    totals["existing_discriminates"]+=any(t["old"]!=t["new"] for t in result["tests"])
    findings=assess(fields,new,tests,"benchmark","symbolic")
    added=[dict(input=t["input"],expected=t["expected"]) for t in findings["selections"]]
    totals["additional"]+=len(added)
    totals["holdout_after"]+=any(Fraction(t["input"]["x"])==k for t in tests+added)
    totals["holdout_before"]+=any(Fraction(t["input"]["x"])==k for t in tests)
    totals["detected_before"]+=findings["score_numerator"]
    totals["denominator"]+=findings["score_denominator"]
    totals["detected_after"]+=assess(fields,new,tests+added,"benchmark","symbolic")["score_numerator"]
totals.update(dataset_sha256=digest,elapsed_seconds=round(perf_counter()-start,4))
print(json.dumps(totals,indent=2))

