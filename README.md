# Career Ops Toolkit

Local-first tools for organizing a job search without inventing evidence or automatically submitting applications. Inspired by the modular workflow approach of [Rubicon's Career-Ops projects](https://github.com/rubicon) and [Career-Ops](https://github.com/santifer/career-ops). This is an independent implementation, not a fork or a compatible Career-Ops plugin.

## Modules

| Module | Purpose |
| --- | --- |
| [ScamShield](scamshield/) | Review job offers and messages for five common warning signs offline |
| [Job lead triage](lead_triage.py) | Deduplicate a local lead export and prioritize role relevance |
| [Evidence gate](evidence_gate.py) | Compare explicit job requirements with tagged candidate evidence |
| [Application tracker](tracker.py) | Track applied, not applied and missed states in a local SQLite database |
| [AI skills](skills/) | Reusable agent instructions for reviewing evidence and applications |

## Run

For ScamShield, open [scamshield/index.html](scamshield/index.html) locally in a browser. Select **Job offer** and then **Review message** to try a fictional upfront fee request. The tool uses phrase rules and cannot verify an employer.

### Python modules

Python 3.10+; standard library only. From this directory:

```sh
python lead_triage.py examples/leads.json
python evidence_gate.py examples/evidence.json
python tracker.py demo.sqlite add DEMO-1 "Example SOC Analyst"
python tracker.py demo.sqlite status DEMO-1 applied
python tracker.py demo.sqlite list
python -m unittest -v
```

The samples contain fictional employers and evidence. No network access, API keys, personal data or automated submissions are required. The triage tool does not verify that links are live or infer visa eligibility. Evidence tags must be verified by the applicant; matching tags do not establish qualification. The database is local and ignored by Git.

## Sample output excerpt

The first lead scores two points for SOC and two for English. The deduplication key drops tracking parameters and default HTTP or HTTPS ports while keeping other ports and job IDs. Availability stays unverified.

```json
{
  "title": "Junior SOC Analyst",
  "url_key": "https://example.com/job/1",
  "score": 4,
  "availability": "unverified"
}
```

## Review mandatory and optional gaps

Remove the fictional lab report from the example. Security monitoring becomes a gap, but only German C1 appears in the mandatory list. Python still has a source to review.

Run from the repository root in Bash or Zsh.

```sh
python <<'PY'
import json
from evidence_gate import assess

with open("examples/evidence.json", encoding="utf-8") as source:
    data = json.load(source)

data["evidence"] = [e for e in data["evidence"] if e["id"] != "E2"]
report = assess(data)
for row in report["requirements"]:
    print(row["requirement"], row["status"])
print("Mandatory gaps", report["mandatory_gaps"])
PY
```

Expected output

```text
Python review_evidence
German C1 gap
Security monitoring gap
Mandatory gaps ['German C1']
```

## Roadmap

- Add employer ATS adapters with canonical-link verification.
- Add a browser capture extension with explicit consent and local export.
- Develop an evidence-backed document generation pipeline.
- Evaluate actual upstream Career-Ops plugin compatibility before publishing an integration.
