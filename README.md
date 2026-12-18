# Career Ops Toolkit

Local-first tools for organizing a job search without inventing evidence or automatically submitting applications. Inspired by the modular workflow approach of [Rubicon's Career-Ops projects](https://github.com/rubicon) and [Career-Ops](https://github.com/santifer/career-ops). This is an independent implementation, not a fork or a compatible Career-Ops plugin.

## Modules

| Module | Purpose |
| --- | --- |
| [Job lead triage](lead_triage.py) | Deduplicate a local lead export and prioritize role relevance |
| [Evidence gate](evidence_gate.py) | Compare explicit job requirements with tagged candidate evidence |
| [Application tracker](tracker.py) | Track applied, not applied and missed states in a local SQLite database |
| [AI skills](skills/) | Reusable agent instructions for reviewing evidence and applications |

## Run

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

## Roadmap

- Add employer ATS adapters with canonical-link verification.
- Add a browser capture extension with explicit consent and local export.
- Develop an evidence-backed document generation pipeline.
- Evaluate actual upstream Career-Ops plugin compatibility before publishing an integration.
