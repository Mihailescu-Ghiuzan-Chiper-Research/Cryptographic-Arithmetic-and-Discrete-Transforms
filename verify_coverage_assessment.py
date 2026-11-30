"""Verify the complementary publication set and calculate relation frequencies."""
from pathlib import Path
import csv,json,collections
P=Path(__file__).resolve().parent
A=json.loads((P/'coverage_assessment.json').read_text(encoding='utf-8'))
C=json.loads((P/'corpus.json').read_text(encoding='utf-8'))
S=json.loads((P/'literature_search_snapshot.json').read_text(encoding='utf-8'))
assert len(A)==26 and len({r['doi'].lower() for r in A})==26
assert not ({r['doi'].lower() for r in A}&{r['locator'].lower() for r in C})
assert {r['result_id'] for r in A}=={r['result_id'] for r in S['results'] if r['decision']=='Retained for coverage assessment'}
assert all(r['selection']=='Retained in coverage assessment' and r['finding'] and r['interpretation_boundary'] and r['evidence_basis'] for r in A)
R=collections.Counter(s.strip() for r in A for s in r['relations'].split(';'))
assert set(R)=={'R'+str(i) for i in range(1,8)}
(P/'results').mkdir(exist_ok=True)
with (P/'results'/'coverage_relation_summary.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f); w.writerow(['relation','mapped_coverage_records']);w.writerows(sorted(R.items()))
print(json.dumps({'coverage_records':len(A),'distinct_DOIs':len(set(r['doi'].lower() for r in A)),'relation_coverage':dict(sorted(R.items())),'evidence_roles':dict(collections.Counter(r['role'] for r in A))},indent=2))
