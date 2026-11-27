import json
import unittest
import sqlite3

from backend.repository import imported
from backend.verification import compare, compile_rule
from backend.test_workspace import WorkspaceTests as _HTTP


class ReleaseTests(unittest.TestCase):
    def test_legacy_snapshot_requires_reassessment(self):
        from backend import repository
        with sqlite3.connect(":memory:") as db:
            repository.schema(db)
            repository.save(db,"sample","report",{"snapshot":[]})
            self.assertTrue(repository.read(db,"sample")["reports"][0]["stale"])

    setUp = _HTTP.setUp
    start = _HTTP.start
    stop = _HTTP.stop
    request = _HTTP.request

    def test_revision_lifecycle(self):
        path = "/api/workspace/" + json.loads(self.request("/api/projects", b'{"name":"Synthetic QA"}')[1])["id"]

        def call(action, expected_status=200, **data):
            code, raw = self.request(path, json.dumps(dict(action=action, **data)).encode())
            self.assertEqual(code, expected_status, raw)
            return json.loads(raw)

        for req in ("VT-001", "VT-002"):
            call("sample", requirement=req)
        docs = call("list")["documents"]
        for doc in docs:
            call("approve", document=doc["id"], digest=doc["digest"])
        a, b, t, _, target, _ = docs
        ids = dict(old=a["id"], new=b["id"], tests=t["id"], backend="symbolic")
        call("import", 422, **{k:b[k] for k in ("content","filename","requirement")})
        proposal = call("propose_link", source=b["id"], target=target["id"])
        prior = call("compare", **ids)
        self.assertFalse(prior["dependency_paths"])
        call("review_link", link=proposal["id"], status="confirmed")
        call("review_link", 422, link=proposal["id"], status="rejected")
        call("review", 422, report=prior["id"], decision="accepted")
        r = call("compare", **ids)
        self.assertEqual(r["dependency_paths"], [[dict(source="VT-001", target="VT-002", origin="reviewed inference")]])
        for decision in ("rejected", "accepted"):
            call("review", report=r["id"], decision=decision)
        newer = call("import", filename=b["filename"], requirement=b["requirement"], content=b["content"]+" ")
        call("compare", 422, **dict(ids, new=newer["id"]))
        self.stop()
        self.start()
        state = call("list")
        self.assertEqual(state["documents"][1]["content"], b["content"])
        snapshot = state["reports"][-1]
        self.assertTrue(snapshot["stale"])
        self.assertEqual(snapshot["result"], r["result"])
        self.assertEqual([x["decision"] for x in snapshot["review_history"]], ["rejected", "accepted"])
        call("review", 422, report=r["id"], decision="accepted")

    def test_strict_input_boundaries(self):
        self.assertEqual(self.request("/api/projects", b'{"name":"one","name":"two"}')[0], 422)
        self.assertEqual(self.request("/api/projects", b'{"name":"Synthetic"}', Origin="http://127.0.0.1:3000")[0], 403)
        with self.assertRaisesRegex(ValueError,"Duplicate JSON"):
            imported(dict(filename="x.json",content='{"fields":{},"fields":{}}',requirement="X"))
        leaf=["eq","flag",True]
        branch=["any", *([leaf]*8)]
        with self.assertRaisesRegex(ValueError,"256 nodes"):
            compile_rule(["all", *([["all", *([branch]*8)]]*8)], {"flag":{"type":"bool"}})

    def test_long_enum_symbolic(self):
        long_member="x"*64
        fields={"role":{"type":"enum","values":[long_member,"other"]}}
        result=compare(fields,["eq","role",long_member],["eq","role","other"],[],"symbolic")
        self.assertEqual(result["status"],"verified_difference")


del _HTTP
