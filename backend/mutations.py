"""Bounded single-site mutations and deterministic candidate selection."""
from fractions import Fraction
from time import monotonic
from .verification import compare, compile_rule, domain, reference

BOUNDARY = {"lt":"le","le":"lt","gt":"ge","ge":"gt"}
INVERT = {"eq":"ne","ne":"eq","lt":"ge","ge":"lt","gt":"le","le":"gt"}


def variants(node, fields):
    op,*args=node
    if op in ("all","any","not"):
        if op=="all" and len(args)>1:
            yield "replace AND with OR", ["any",*args]
            for i in range(len(args)):
                yield "drop mandatory condition", ["all",*args[:i],*args[i+1:]]
        for i,child in enumerate(args):
            for reason,modified in variants(child,fields):
                yield reason,[op,*args[:i],modified,*args[i+1:]]
        return
    name,x=args
    f=fields[name]
    yield "invert comparison",[INVERT[op],name,x]
    if op in BOUNDARY:
        yield "change inclusive boundary",[BOUNDARY[op],name,x]
    if f["type"] in ("int","rational"):
        shifted=Fraction(x)+1
        if Fraction(f["min"])<=shifted<=Fraction(f["max"]) and len(str(shifted))<=40:
            yield "increase threshold by one unit",[op,name,int(shifted) if f["type"]=="int" else str(shifted)]
    elif f["type"]=="bool":
        yield "invert Boolean condition",[op,name,not x]
    else:
        for role in f["values"]:
            if role!=x:
                yield "substitute enum member",[op,name,role]


def assess(fields,rule,tests,revision,backend="finite"):
    domain(fields)
    approved=compile_rule(rule,fields)
    baseline=compare(fields,rule,rule,tests,backend)
    valid=[t["input"] for t in baseline["tests"] if t["matches"]]
    records=[]
    candidates=[]
    seen=set()
    deadline=monotonic()+4
    truncated=False
    for reason,mutant in variants(rule,fields):
        key=repr(mutant)
        if key in seen:
            continue
        seen.add(key)
        if len(records)>=32 or monotonic()>deadline:
            truncated=True
            break
        fn=compile_rule(mutant,fields)
        killed=any(fn(r)!=approved(r) for r in valid)
        status="detected"
        if not killed:
            result=compare(fields,rule,mutant,[],backend)
            status={"verified_difference":"undetected","equivalent_within_finite_domain":"equivalent",
                    "equivalent_within_partitions":"equivalent","unsupported_domain":"unsupported"}.get(result["status"],"unresolved")
            if result["witness"]:
                row=result["witness"]["input"]
                if row not in candidates:
                    candidates.append(row)
        records.append(dict(witness=result["witness"] if not killed else None,id=f"M{len(records)+1}",revision=revision,operator=reason,expression=mutant,
                            applicability="Single compatible typed site in the approved domain",status=status))
    remaining={m["id"]:m for m in records if m["status"]=="undetected"}
    candidate_count=len(candidates)
    selections=[]
    while remaining and candidates:
        coverage=[[i for i,m in remaining.items() if reference(m["expression"],r,fields)!=approved(r)] for r in candidates]
        index=max(range(len(candidates)),key=lambda i:len(coverage[i]))
        if not coverage[index]:
            break
        row=candidates.pop(index)
        selections.append(dict(input=row,expected=approved(row),kills=coverage[index],source=backend))
        for i in coverage[index]:
            del remaining[i]
    counts={s:sum(m["status"]==s for m in records) for s in ("detected","undetected","equivalent","unsupported","unresolved")}
    denominator=counts["detected"]+counts["undetected"]
    return dict(candidate_count=candidate_count,mutants=records,counts=counts,scope_truncated=truncated,score_denominator=denominator,
                score_numerator=counts["detected"],score=None if not denominator else counts["detected"]/denominator,
                selections=selections)

