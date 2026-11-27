"""Build and verify a local migration ZIP from explicit project areas."""
import hashlib
import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT=Path(__file__).resolve().parents[1]
SCOPES={"backend":{".py",".txt"}, "frontend":{".html",".json",".css",".tsx",".mjs"},
        "benchmarks":{".py",".json"},"samples":{".json",".csv"},"scripts":{".py",".mjs"},
        "docs":{".md"},"codex-evidence":{".md",".csv",".json",".png"},
        "experiments/solver_spike":{".py",".md",".lock",".txt"}}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--release",action="store_true")
    release=parser.parse_args().release
    selected=[ROOT/x for x in ("AGENTS.md","README.md","LICENSE",".gitignore",".env.example",".github/workflows/ci.yml")]
    for scope,suffixes in SCOPES.items():
        for p in (ROOT/scope).rglob("*"):
            parts=p.relative_to(ROOT/scope).parts
            if any(x.startswith(".") or x.lower() in {"__pycache__","node_modules","private","confidential","customer-data"} for x in parts):
                continue
            if p.name=="GOOGLE_FORM_ANSWERS.md":
                continue  # Private founder worksheet, including after it is filled.
            if p.is_file() and p.suffix in suffixes:
                if p.is_symlink() or ROOT not in p.resolve().parents:
                    raise ValueError("Unexpected linked file")
                selected.append(p)
    archive=ROOT/"local-data"/("ValidTrace-v1.0.0-hackathon.zip" if release else "validtrace-migration.zip")
    archive.parent.mkdir(exist_ok=True)
    inventory={}
    temporary=archive.with_suffix(".tmp")
    with ZipFile(temporary,"w",ZIP_DEFLATED) as z:
        for p in sorted(selected):
            name=p.relative_to(ROOT).as_posix()
            data=p.read_bytes()
            inventory[name]={"sha256":digest(data),"bytes":len(data)}
            z.writestr(name,data)
        z.writestr("INVENTORY.json",json.dumps(inventory,indent=2))
    with ZipFile(temporary) as z:
        assert set(z.namelist())==set(inventory)|{"INVENTORY.json"}
        assert json.loads(z.read("INVENTORY.json"))==inventory
        for name,entry in inventory.items():
            data=z.read(name)
            assert len(data)==entry["bytes"] and digest(data)==entry["sha256"]
    temporary.replace(archive)
    checksum=digest(archive.read_bytes())
    archive.with_suffix(".sha256").write_text(checksum+"  "+archive.name+"\n",encoding="ascii")
    print(len(inventory),"payload files verified",checksum)

if __name__=="__main__":
    main()
