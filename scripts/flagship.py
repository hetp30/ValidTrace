"""Run as python -m scripts.flagship against the running loopback application."""
import argparse
import json
import os
from fractions import Fraction
from pathlib import Path
from time import perf_counter
from urllib.request import Request, build_opener, ProxyHandler

ROOT = "http://127.0.0.1:" + str(int(os.environ.get("VALIDTRACE_PORT",8765)))
http = build_opener(ProxyHandler({}))


def post(path, data):
    req = Request(ROOT+path, json.dumps(data).encode(), {"Content-Type":"application/json"})
    with http.open(req, timeout=30) as response:
        return json.load(response)


def oracle(req, row):
    if req=="VT-001":
        t=Fraction(row["t"])
        assert 0<=t<=10
        return 2<=t<=8, 2<=t<=6
    if req=="VT-002":
        m=Fraction(row["m"])
        assert 0<=m<=100 and type(row["a"]) is bool and type(row["c"]) is bool
        old=m>=95 and row["c"]
        return old, old and row["a"]
    n,role=row["n"],row["role"]
    assert type(n) is int and 0<=n<=2000 and role in ("operator","supervisor","viewer")
    return n<=1000 and role!="viewer", (role=="operator" and n<=500) or (role=="supervisor" and n<=1000)


def run(output):
    captures=[]
    for req,engine in (("VT-001","symbolic"),("VT-002","symbolic"),("VT-003","finite")):
        project=post("/api/projects",{"name":"Synthetic demonstration "+req})["id"]
        def call(action, **data):
            return post("/api/workspace/"+project,dict(action=action,**data))
        call("sample",requirement=req)
        docs=call("list")["documents"]
        for d in docs:
            call("approve", document=d["id"], digest=d["digest"], actor="synthetic automation")
        start=perf_counter()
        r=call("compare",old=docs[0]["id"],new=docs[1]["id"],tests=docs[2]["id"],backend=engine)
        elapsed=perf_counter()-start
        w=r["result"]["witness"]
        outcomes=oracle(req,w["input"])
        assert outcomes==(w["old"],w["new"]) and outcomes[0]!=outcomes[1]
        for selection in r["adequacy"]["selections"]:
            assert oracle(req, selection["input"])[1]==selection["expected"]
        call("review", report=r["id"], decision="accepted",actor="synthetic automation")
        report=call("list")["reports"][-1]
        captures.append(dict(project=project,domain=docs[1]["model"]["fields"],report=report,
                             independently_checked=True,approval_context="Synthetic test actions",
                             assessment_seconds=elapsed))
        print(req,engine,w,r["adequacy"]["counts"],len(r["adequacy"]["selections"]), ROOT+"/workspace?project="+project)
    if output:
        output.write_text(json.dumps(captures,indent=2),encoding="utf-8")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    run(parser.parse_args().output)
