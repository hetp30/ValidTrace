"""Build and test the runnable archive in a separate workspace, using only stdlib."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import socket
import subprocess
import sys
import tempfile
import time
from urllib.request import build_opener, ProxyHandler
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parents[1]
OUTPUT=ROOT/"local-data"
NAME="ValidTrace-v1.0.0-hackathon"
DOCS=("user-guide","supported-requirements","mathematical-methodology","benchmark-report",
      "security-review","known-limitations","troubleshooting","submission/demo-script",
      "submission/project-description","submission/judging-matrix","submission/submission-checklist")
PATTERNS=[rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",rb"gh[pousr]_[A-Za-z0-9]{36,}",
          rb"AKIA[0-9A-Z]{16}",rb"(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{32,}"]
PYTHON=[sys.executable,"-E","-S"]

def run(root,*args,env=None):
    result=subprocess.run([*PYTHON,*args],cwd=root,env=env,capture_output=True,text=True,timeout=120)
    if result.returncode:
        raise RuntimeError(result.stderr[-3000:])
    return result

def verify():
    run(ROOT,"-m","scripts.package_portable","--release")
    archive=OUTPUT/(NAME+".zip")
    digest=hashlib.sha256(archive.read_bytes()).hexdigest()
    assert archive.with_suffix(".sha256").read_text().split()[0]==digest
    with tempfile.TemporaryDirectory() as tmp:
        clean=Path(tmp)
        with ZipFile(archive) as z:
            inv=json.loads(z.read("INVENTORY.json"))
            assert len(z.namelist())==len(inv)+1 and set(z.namelist())==set(inv)|{"INVENTORY.json"}
            for name,meta in inv.items():
                p=PurePosixPath(name)
                assert not p.is_absolute() and ".." not in p.parts and ":" not in name and "\\" not in name
                assert p.name!="GOOGLE_FORM_ANSWERS.md" and not set(p.parts)&{".git",".venv","local-data","__pycache__"}
                data=z.read(name)
                assert len(data)==meta["bytes"] and hashlib.sha256(data).hexdigest()==meta["sha256"]
                if p.suffix!=".png" and any(re.search(pattern,data) for pattern in PATTERNS):
                    raise ValueError("Review potential credential in "+name)
            z.extractall(clean)
        for doc in DOCS:
            assert (clean/"docs"/(doc+".md")).stat().st_size>100
        for link in re.findall(r"\]\(([^)]+)\)",(clean/"README.md").read_text(encoding="utf-8")):
            if not link.startswith(("http","#")):
                assert (clean/link).exists(),link
        tests=run(clean,"-m","unittest","discover","-s","backend","-v")
        assert re.search(r"^OK$",tests.stderr,re.M)
        count=int(re.search(r"Ran (\d+) tests",tests.stderr)[1])
        replay=json.loads(run(clean,"-m","benchmarks.run").stdout)
        original=json.loads((clean/"benchmarks/results.json").read_text())
        assert all(replay[k]==v for k,v in original.items() if k!="elapsed_seconds")
        with socket.socket() as probe:
            probe.bind(("127.0.0.1",0))
            port=probe.getsockname()[1]
        env=dict(os.environ,VALIDTRACE_PORT=str(port),VALIDTRACE_DB=str(clean/"demo.sqlite3"))
        server=subprocess.Popen([*PYTHON,"-m","backend.app"],env=env,cwd=clean,stderr=subprocess.DEVNULL)
        try:
            http=build_opener(ProxyHandler({}))
            for _ in range(80):
                if server.poll() is not None: raise RuntimeError("Service exited before startup")
                try:
                    with http.open(f"http://127.0.0.1:{port}/api/health",timeout=1) as response:
                        assert json.load(response)["analysis"]=="portable"
                    break
                except OSError: time.sleep(.1)
            else: raise RuntimeError("Extracted service did not start")
            run(clean,"-m","scripts.flagship","--output","reports.json",env=env)
            reports=json.loads((clean/"reports.json").read_text())
            assert len(reports)==3 and all(r["independently_checked"] for r in reports)
        finally:
            server.terminate()
            server.wait(timeout=10)
    summary=dict(archive=archive.name,sha256=digest,files=len(inv),tests=count,benchmark=replay,
                 scenarios=[dict(requirement=r["report"]["requirement"],witness=r["report"]["result"]["witness"]) for r in reports])
    (OUTPUT/(NAME+".verification.json")).write_text(json.dumps(summary,indent=2),encoding="utf-8")
    print(json.dumps(summary,indent=2))

if __name__=="__main__":
    verify()
