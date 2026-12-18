"""Rank local job leads without fetching or claiming live availability."""
import argparse
import json
import re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

TERMS = ("cybersecurity", "security", "soc", "grc", "incident response", "osint", "fintech", "privacy")

def canonical_key(url):
    p = urlsplit(url)
    if p.scheme.lower() not in ("https", "http") or not p.hostname or p.username or p.password:
        raise ValueError("Expected a public HTTP(S) URL without credentials")
    host = p.hostname.lower()
    if ":" in host:
        host = f"[{host}]"
    if p.port is not None and p.port != {"https": 443, "http": 80}[p.scheme]:
        host += f":{p.port}"
    query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in {"fbclid", "gclid"}]
    return urlunsplit((p.scheme.lower(), host, p.path or "/", urlencode(sorted(query)), ""))

def triage(leads):
    seen = set()
    ranked = []
    for lead in leads:
        key = canonical_key(lead["url"])
        if key in seen:
            continue
        seen.add(key)
        title = lead["title"].casefold()
        matches = [t for t in TERMS if re.search(r"\b" + re.escape(t) + r"\b", title)]
        language = lead.get("language", "unknown").casefold()
        score = 2 * len(matches) + (2 if language == "english" else -2 if language == "german required" else 0)
        ranked.append({**lead, "url_key": key, "score": score, "matched_terms": matches,
                       "availability": "unverified"})
    return sorted(ranked, key=lambda x: (-x["score"], x["title"].casefold(), x["url_key"]))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as handle:
        print(json.dumps(triage(json.load(handle)), indent=2))
