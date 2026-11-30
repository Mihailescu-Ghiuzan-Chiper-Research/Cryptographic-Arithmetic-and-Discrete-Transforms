"""Reconcile the observed literature-search results with the analytical corpus."""
from pathlib import Path
import json, collections
P=Path(__file__).resolve().parent
s=json.loads((P/'literature_search_snapshot.json').read_text(encoding='utf-8'))
r=s['results']; q=s['queries']; corpus=json.loads((P/'corpus.json').read_text(encoding='utf-8'))
ids={x['id'] for x in corpus}; seen=set(); counts=collections.Counter()
for x in r:
    assert x['batch'] in {v['batch'] for v in q}
    assert (not x['corpus_id']) or x['corpus_id'] in ids
    dup=x['work_key'] in seen
    assert dup == (x['decision']=='Duplicate result')
    seen.add(x['work_key']); counts[x['decision']]+=1
assert dict(counts)==s['counts']
assert len(r)==49 and len(r)==sum(counts.values())
matched=sorted({x['corpus_id'] for x in r if x['corpus_id']})
assert matched==s['reidentified_corpus_ids']
summary={'result_pages':len(r),'unique_result_entities':len(seen),'decisions':dict(counts),'matched_corpus_ids':matched}
output=P/'results'; output.mkdir(exist_ok=True)
(output/'literature_search_summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2))
