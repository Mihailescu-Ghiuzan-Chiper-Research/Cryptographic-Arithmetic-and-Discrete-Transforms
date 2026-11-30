"""Verify source identifiers, relation assignments and focal-appraisal counts."""
from pathlib import Path
from collections import Counter
import csv
import json
import re

ROOT = Path(__file__).resolve().parent
records = json.loads((ROOT / "corpus.json").read_text(encoding="utf-8"))
by_id = {r["id"]: r for r in records}
assert len(records) == len(by_id) == 84
with (ROOT / "S1_bibliography.csv").open(encoding="utf-8-sig", newline="") as handle:
    bibliography = list(csv.reader(handle))
assert len(bibliography) == 85
assert len({r["locator"].strip().lower() for r in records}) == 84
with (ROOT / "S10_claim_appraisal.csv").open(encoding="utf-8", newline="") as handle:
    claims = list(csv.DictReader(handle))
assert len(claims) == len({row["Claim ID"] for row in claims}) == 10
levels = Counter()
relations = set()
for row in claims:
    source_ids = [s.strip() for s in row["Source IDs"].split(";")]
    sources = [by_id[s] for s in source_ids]
    references = {int(n) for n in re.findall(r"\[(\d+)\]", row["Source reference and evidence basis"])}
    assert references == {r["reference"] for r in sources}, row["Claim ID"]
    coded = {v for r in sources for key in ("D", "C") for v in r[key]}
    applicable = {s.strip() for s in row["Relations"].split(";")}
    assert applicable <= coded, row["Claim ID"]
    assert row["Scoped proposition"] and row["Inference boundary"]
    relations.update(applicable)
    levels[row["Evidence strength"]] += 1
assert relations == {f"R{i}" for i in range(1, 8)}
assert levels == {"Strong": 3, "Moderate": 5, "Limited": 2}
with (ROOT / "S11_synthesis_traceability.csv").open(encoding="utf-8", newline="") as handle:
    contributions = list(csv.DictReader(handle))
assert len(contributions) == 5
assert all(all(row.values()) for row in contributions)
for row in contributions:
    for source_id in re.findall(r"\b[A-Z]\d{2}\s*\[", row["Source evidence and identifiers"]):
        assert source_id.split()[0].rstrip("[") in by_id
summary = {"analytical_records": len(records), "focal_propositions": len(claims), "evidence_strength": dict(sorted(levels.items())), "relations_represented": sorted(relations), "traceability_entries": len(contributions)}
(ROOT / "results" / "claim_appraisal_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, indent=2))
