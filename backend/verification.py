"""Reviewed, bounded rules. All inputs are inert JSON data."""
from fractions import Fraction
from itertools import product
from math import prod
import operator
import re
from time import monotonic

OPS = dict(eq=operator.eq, ne=operator.ne, gt=operator.gt, ge=operator.ge,
           lt=operator.lt, le=operator.le)
LIMIT = 8192


def require(condition, message):
    if not condition:
        raise ValueError(message)


def value(field, raw):
    kind = field["type"]
    if kind == "bool":
        require(type(raw) is bool, "Expected Boolean")
    elif kind == "enum":
        require(type(raw) is str and raw in field["values"], "Unknown enum member")
    elif kind == "int":
        require(type(raw) is int and abs(raw) <= 10**12, "Expected bounded integer")
    elif kind == "rational":
        require(type(raw) is str and len(raw) <= 40 and re.fullmatch(r"-?\d+(?:\.\d+|/[1-9]\d*)?",raw), "Expected exact numeric text")
        return Fraction(raw)
    else:
        raise ValueError("Unsupported field type")
    return raw


def domain(fields):
    require(isinstance(fields,dict) and 0 < len(fields) <= 16,"Invalid field count")
    choices = []
    for name, f in fields.items():
        require(re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]{0,39}",name) and isinstance(f,dict),"Invalid field")
        kind = f.get("type")
        keys = {"bool":{"type"},"enum":{"type","values"},"int":{"type","min","max","unit"},
                "rational":{"type","min","max","unit"}}
        require(kind in keys and set(f)==keys[kind],"Invalid field declaration")
        if kind=="bool":
            choices.append((False,True))
        elif kind=="enum":
            values=f["values"]
            require(isinstance(values,list) and 0<len(values)<=32 and all(isinstance(s,str) and 0<len(s)<=64 for s in values) and len(set(values))==len(values),"Invalid enum")
            choices.append(values)
        else:
            lo,hi=value(f,f["min"]),value(f,f["max"])
            require(lo<=hi and isinstance(f["unit"],str) and 0<len(f["unit"])<=64,"Invalid range or unit")
            choices.append(range(lo,hi+1) if kind=="int" else None)
    return choices


def compile_rule(node, fields, depth=0, budget=None):
    if budget is None:
        budget=[256]
    budget[0]-=1
    require(budget[0]>=0,"Expression exceeds 256 nodes")
    require(depth<8 and isinstance(node,list) and 2<=len(node)<=9,"Invalid expression")
    op,*args=node
    if op in ("all","any","not"):
        require(op!="not" or len(args)==1,"Invalid negation")
        children=[compile_rule(a,fields,depth+1,budget) for a in args]
        if op=="not":
            return lambda row:not children[0](row)
        combine=all if op=="all" else any
        return lambda row:combine(child(row) for child in children)
    require(isinstance(op,str) and op in OPS and len(args)==2,"Unsupported comparison")
    name,raw=args
    require(isinstance(name,str) and name in fields,"Unknown field")
    f=fields[name]
    require(f["type"] in ("int","rational") or op in ("eq","ne"),"Invalid comparison type")
    target=value(f,raw)
    return lambda row:OPS[op](value(f,row[name]),target)


def check_input(fields,row):
    require(isinstance(row,dict) and row.keys()==fields.keys(),"Missing or extra input")
    for name,f in fields.items():
        x=value(f,row[name])
        if "min" in f:
            require(value(f,f["min"])<=x<=value(f,f["max"]),"Input outside approved domain")


def reference(node,row,fields):
    op,*args=node
    if op=="not":
        return not reference(args[0],row,fields)
    if op in ("all","any"):
        results=[reference(a,row,fields) for a in args]
        return False not in results if op=="all" else True in results
    name,target=args
    left,right=value(fields[name],row[name]),value(fields[name],target)
    order=(left>right)-(left<right)
    return order in {"eq":(0,), "ne":(-1,1), "lt":(-1,), "le":(-1,0), "gt":(1,), "ge":(0,1)}[op]


def partitions(fields, rules, choices):
    """One exact representative per nonempty truth-invariant cell."""
    cuts = {name: set() for name in fields}
    def visit(node):
        op, *args = node
        if op in ("all", "any", "not"):
            for child in args:
                visit(child)
        else:
            name, raw = args
            if fields[name]["type"] in ("rational", "int"):
                cuts[name].add(value(fields[name], raw))
    for rule in rules:
        visit(rule)
    axes = []
    for (name, field), ordinary in zip(fields.items(), choices):
        if field["type"] not in ("rational", "int"):
            axes.append(ordinary)
            continue
        lo, hi = (value(field,field[k]) for k in ("min","max"))
        points = sorted({lo, hi} | {x for x in cuts[name] if lo <= x <= hi})
        reps = set(points)
        for left, right in zip(points, points[1:]):
            if field["type"] == "rational":
                reps.add((left + right) / 2)
            elif left + 1 < right:
                reps.add(left + 1)
        axes.append([str(x) if field["type"]=="rational" else x for x in sorted(reps)])
    return axes


def compare(fields,old,new,tests,backend="finite"):
    choices=domain(fields)
    first,last=compile_rule(old,fields),compile_rule(new,fields)
    require(isinstance(tests,list) and len(tests)<=128,"Test count exceeds limit")
    results=[]
    for test in tests:
        require(isinstance(test,dict) and set(test)=={"input","expected"} and type(test["expected"]) is bool,"Invalid test")
        check_input(fields,test["input"])
        a,b=first(test["input"]),last(test["input"])
        results.append(dict(input=test["input"],old=a,new=b,expected=test["expected"],matches=b==test["expected"]))
    out=dict(backend=backend,tests=results,checked=0,limit=LIMIT,witness=None)
    if backend=="z3":
        return dict(out,status="solver_unavailable")
    require(backend in ("finite","symbolic"),"Unknown backend")
    if backend=="symbolic":
        choices=partitions(fields,(old,new),choices)
        if any(f["type"]=="rational" and any(len(x)>40 for x in axis)
               for f,axis in zip(fields.values(),choices)):
            return dict(out,status="resource_limit")
    if None in choices:
        return dict(out,status="unsupported_domain")
    if prod(map(len,choices))>LIMIT:
        return dict(out,status="resource_limit")
    deadline=monotonic()+2
    for items in product(*choices):
        if monotonic()>deadline:
            return dict(out,status="resource_limit")
        row=dict(zip(fields,items))
        out["checked"]+=1
        a,b=first(row),last(row)
        if a!=b:
            check_input(fields,row)
            if (reference(old,row,fields),reference(new,row,fields))!=(a,b):
                return dict(out,status="inconclusive")
            return dict(out,status="verified_difference",witness=dict(input=row,old=a,new=b))
    return dict(out,status="equivalent_within_partitions" if backend=="symbolic" else "equivalent_within_finite_domain")

