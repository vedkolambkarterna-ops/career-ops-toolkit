"""Map explicit requirements to user-supplied evidence tags."""
import argparse
import json

def normalize(tag):
    return " ".join(tag.casefold().split())

def assess(data):
    evidence = data["evidence"]
    requirements = data["requirements"]
    by_tag = {}
    seen = set()
    for item in evidence:
        if item["id"] in seen or not item["source"].strip():
            raise ValueError("Evidence IDs must be unique and sources nonempty")
        seen.add(item["id"])
        for tag in item["tags"]:
            by_tag.setdefault(normalize(tag), []).append(item["id"])
    results = []
    for req in requirements:
        ids = sorted(set(by_tag.get(normalize(req["tag"]), [])))
        results.append({"requirement": req["tag"], "status": "review_evidence" if ids else "gap",
                        "evidence_ids": ids, "mandatory": bool(req.get("mandatory", False))})
    return {"requirements": results,
            "mandatory_gaps": [r["requirement"] for r in results if r["mandatory"] and r["status"] == "gap"]}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as handle:
        print(json.dumps(assess(json.load(handle)), indent=2))
