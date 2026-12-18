import sqlite3
import unittest
from lead_triage import triage, canonical_key
from evidence_gate import assess
from tracker import init, add, change, entries

class LeadTests(unittest.TestCase):
    def test_port_normalization(self):
        base = "https://example.com/job"
        self.assertEqual(canonical_key("https://EXAMPLE.com:443/job"), base)
        self.assertNotEqual(canonical_key("https://example.com:8443/job"), base)
        self.assertEqual(canonical_key("http://[::1]:80/job"), "http://[::1]/job")

    def test_dedup(self):
        a = dict(title="SOC Analyst",url="https://example.com/job/1",language="English")
        self.assertEqual(len(triage([a,{**a,"url":a["url"]+"?utm_source=a"}])),1)
    def test_preserve_id(self):
        self.assertNotEqual(canonical_key("https://example.com/?id=1"),canonical_key("https://example.com/?id=2"))
    def test_reject_scheme(self):
        with self.assertRaises(ValueError):
            canonical_key("file:///etc/passwd")

class EvidenceTests(unittest.TestCase):
    def test_gap(self):
        result = assess({"requirements":[{"tag":"Python","mandatory":True},{"tag":"C1","mandatory":True}],
                         "evidence":[{"id":"E1","source":"sample","tags":["python"]}]})
        self.assertEqual(result["mandatory_gaps"],["C1"])
    def test_unverified(self):
        result = assess({"requirements":[{"tag":"Python"}],"evidence":[{"id":"E1","source":"sample","tags":["Python"]}]})
        self.assertEqual(result["requirements"][0]["status"],"review_evidence")

class TrackerTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        init(self.db)
    def tearDown(self):
        self.db.close()
    def test_transition(self):
        add(self.db,"1","Analyst")
        self.assertEqual(entries(self.db)[0]["status"],"not applied")
        change(self.db,"1","applied")
        self.assertEqual(entries(self.db)[0]["status"],"applied")
    def test_unknown(self):
        with self.assertRaises(KeyError):
            change(self.db,"2","missed")
    def test_invalid(self):
        with self.assertRaises(ValueError):
            change(self.db,"1","invented")
