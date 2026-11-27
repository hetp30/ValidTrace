"""Append-only project artifacts and assessed snapshots."""
import csv
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import re
from uuid import uuid4

from .verification import compare, compile_rule, domain, require
from .mutations import assess

SAMPLES=Path(__file__).resolve().parents[1]/"samples"


def schema(db):
    db.execute("""CREATE TABLE IF NOT EXISTS artifacts(
        seq INTEGER PRIMARY KEY, project TEXT NOT NULL REFERENCES projects(id), kind TEXT NOT NULL,
        id TEXT UNIQUE NOT NULL, payload TEXT NOT NULL)""")
    db.execute("CREATE INDEX IF NOT EXISTS artifacts_project ON artifacts(project,seq)")


def save(db,project,kind,data):
    ident=str(uuid4())
    db.execute("INSERT INTO artifacts(project,kind,id,payload) VALUES(?,?,?,?)",
               (project,kind,ident,json.dumps(data)))
    return dict(data,id=ident,kind=kind)


def read(db,project):
    docs=[]
    approvals={}
    reports=[]
    reviews={}
    links={}
    snapshot=[]
    for kind,ident,raw in db.execute("SELECT kind,id,payload FROM artifacts WHERE project=? ORDER BY seq",(project,)):
        data=json.loads(raw)
        if kind in ("approval","document","link_proposal","link_review"):
            snapshot.append(ident)
        if kind=="link_proposal":
            links[ident]=dict(data,id=ident,status="pending")
        elif kind=="link_review":
            links[data["link"]]["status"]=data["status"]
        elif kind=="approval":
            approvals[data["document"]]=data.get("actor","unspecified")
        elif kind=="review":
            reviews.setdefault(data["report"],[]).append(dict(data,id=ident))
        elif kind=="report":
            reports.append(dict(data,id=ident))
        else:
            docs.append(dict(data,id=ident))
    latest={}
    for doc in docs:
        doc["approved"]=doc["id"] in approvals
        doc["approval_context"]=approvals.get(doc["id"])
        latest[doc["requirement"],doc["format"]]=doc["id"]
    for report in reports:
        # Legacy snapshots did not bind approval or dependency events. Preserve
        # their evidence and require a new comparison before further review.
        report["stale"]=report.get("snapshot_version")!=2 or report["snapshot"]!=snapshot
        report["review_history"]=reviews.get(report["id"],[])
        report["review"]=report["review_history"][-1]["decision"] if report["review_history"] else "pending"
    return dict(documents=docs,reports=reports,links=list(links.values()),snapshot=snapshot)


def strict_json(text):
    def unique(pairs):
        result={}
        for key,val in pairs:
            require(key not in result,"Duplicate JSON key")
            result[key]=val
        return result
    return json.loads(text,object_pairs_hook=unique)


def imported(data):
    name,source,req=data["filename"],data["content"],data["requirement"]
    require(isinstance(name,str) and re.fullmatch(r"[\w.-]{1,90}",name) and isinstance(source,str) and 0<len(source.encode())<=32768,"Invalid filename or document size")
    require(isinstance(req,str) and re.fullmatch(r"[\w-]{1,64}",req),"Invalid requirement ID")
    ext=name.rsplit(".",1)[-1].lower()
    result=dict(filename=name,content=source,requirement=req,format=ext,digest=sha256(source.encode()).hexdigest())
    if ext=="json":
        rule=strict_json(source)
        require(isinstance(rule,dict) and set(rule)=={"fields","expression","depends_on"},"Expected fields, expression and depends_on")
        domain(rule["fields"])
        compile_rule(rule["expression"],rule["fields"])
        require(isinstance(rule["depends_on"],list) and len(rule["depends_on"])<=64 and all(isinstance(x,str) and re.fullmatch(r"[\w-]{1,64}",x) for x in rule["depends_on"]),"Invalid links")
        result.update(model=rule,anchor="/expression")
    elif ext=="csv":
        rows=csv.DictReader(StringIO(source))
        require(rows.fieldnames==["input","expected"],"Expected input,expected columns")
        tests=[]
        for row in rows:
            require(len(tests)<128 and row["expected"] in ("true","false") and None not in row,"Invalid test row")
            inputs=strict_json(row["input"])
            require(isinstance(inputs,dict),"Expected input object")
            tests.append(dict(input=inputs,expected=row["expected"]=="true"))
        result.update(tests=tests,anchor="CSV data rows from line 2")
    elif ext=="txt":
        result.update(anchor="line 1",diagnostic="Unmodeled text; supply and review a structured revision.")
    else:
        raise ValueError("Supported formats: JSON, CSV and UTF-8 text")
    return result


def impact(docs,start):
    edges={}
    current={}
    for d in docs:
        if d["format"]=="json":
            current[d["requirement"]]=d
    for req,d in current.items():
        if d["approved"]:
            for parent in d["model"]["depends_on"]:
                edges.setdefault(parent,set()).add(req)
    seen={start}
    queue=[start]
    for req in queue:
        for child in sorted(edges.get(req,())):
            if child not in seen:
                seen.add(child)
                queue.append(child)
    return queue[1:]


def action(db,project,request):
    require(db.execute("SELECT 1 FROM projects WHERE id=?",(project,)).fetchone(),"Unknown project")
    state=read(db,project)
    docs=state["documents"]
    records={d["id"]:d for d in docs}
    op=request["action"]
    actor=request.get("actor","local reviewer")
    require(actor in ("local reviewer","synthetic automation"),"Invalid review context")
    if op=="list":
        return state
    if op=="propose_link":
        left,right=(records[request[k]] for k in ("source","target"))
        require(left["approved"] and right["approved"] and left["format"]==right["format"]=="json" and left["requirement"]!=right["requirement"],"Select approved sources for distinct requirements")
        return save(db,project,"link_proposal",dict(source=left["id"],target=right["id"],provenance="reviewer-proposed inference"))
    if op=="review_link":
        require(any(l["id"]==request["link"] and l["status"]=="pending" for l in state["links"]) and request["status"] in ("confirmed","rejected"),"Invalid link review")
        return save(db,project,"link_review",dict(link=request["link"],status=request["status"]))
    if op=="import":
        doc=imported(request)
        require(not any(d["filename"]==doc["filename"] and d["requirement"]==doc["requirement"] and d["digest"]==doc["digest"] for d in docs),"Identical source revision already imported")
        return save(db,project,"document",doc)
    if op=="sample":
        req=request["requirement"]
        require(req in ("VT-001","VT-002","VT-003"),"Unknown sample")
        require(not any(d["requirement"]==req for d in docs),"Sample already loaded")
        for filename in ("old.json","new.json","tests.csv"):
            data=dict(filename=filename,requirement=req,content=(SAMPLES/req/filename).read_text(encoding="utf-8"))
            save(db,project,"document",imported(data))
        return {"status":"imported for review"}
    if op=="approve":
        doc=records[request["document"]]
        require(doc["digest"]==request["digest"] and doc["format"]!="txt","Review current structured content first")
        if doc["approved"]:
            return {"status":"already approved"}
        return save(db,project,"approval",dict(document=doc["id"],digest=doc["digest"],actor=actor))
    if op=="review":
        require(request["report"] in {r["id"] for r in state["reports"] if not r["stale"]} and request["decision"] in ("accepted","rejected"),"Invalid disposition")
        return save(db,project,"review",dict(report=request["report"],decision=request["decision"],actor=actor))
    require(op=="compare","Unknown action")
    a,b,t=[records[request[key]] for key in ("old","new","tests")]
    require(all(d["approved"] for d in (a,b,t)),"Approve both revisions and test sources first")
    require(a["format"]==b["format"]=="json" and t["format"]=="csv" and a["id"]!=b["id"] and a["requirement"]==b["requirement"]==t["requirement"],"Invalid revision/test mapping")
    old,new=a["model"],b["model"]
    require(old["fields"]==new["fields"],"Shared domain or units differ")
    result=compare(old["fields"],old["expression"],new["expression"],t["tests"],request.get("backend","finite"))
    adequacy=assess(new["fields"],new["expression"],t["tests"],b["id"],result["backend"]) if result["backend"] in ("symbolic","finite") else None
    return save(db,project,"report",dict(requirement=b["requirement"],sources=[{k:d[k] for k in ("id","digest","filename","anchor")} for d in (a,b,t)],
        snapshot=state["snapshot"],snapshot_version=2,result=result,adequacy=adequacy,potential_impact=impact(docs,b["requirement"]),
        dependency_paths=paths(docs,b["requirement"],state["links"]),change=dict(
            fields_modified=old["fields"]!=new["fields"],expression_modified=old["expression"]!=new["expression"],
            dependencies_added=sorted(set(new["depends_on"])-set(old["depends_on"])),
            dependencies_removed=sorted(set(old["depends_on"])-set(new["depends_on"]))),
        link_provenance="Potential impact lists explicit dependencies. Paths also include confirmed inferences between current approved sources.",engine_version="portable-2"))



def paths(docs,start,links):
    current={d["requirement"]:d for d in docs if d["format"]=="json"}
    edges={}
    by_id={d["id"]:r for r,d in current.items() if d["approved"]}
    for child,d in current.items():
        if d["approved"]:
            for parent in d["model"]["depends_on"]:
                edges.setdefault(parent,[]).append((child,"explicit"))
    for link in links:
        if link["status"]=="confirmed" and link["source"] in by_id and link["target"] in by_id:
            edges.setdefault(by_id[link["source"]],[]).append((by_id[link["target"]],"reviewed inference"))
    chains={start:[]}
    queue=[start]
    for parent in queue:
        for child,origin in sorted(edges.get(parent,[])):
            if child not in chains:
                chains[child]=chains[parent]+[dict(source=parent,target=child,origin=origin)]
                queue.append(child)
    return [chains[c] for c in queue[1:]]
