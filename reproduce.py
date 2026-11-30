"""Reproduce the bibliographic crosswalk, relation counts and analytical results.
Python 3.9+; standard library only; run from any directory.
"""
from pathlib import Path
import csv, json, sqlite3, subprocess, sys, math, collections
HERE=Path(__file__).resolve().parent
OUT=HERE/'results'; OUT.mkdir(exist_ok=True)
R=json.loads((HERE/'corpus.json').read_text(encoding='utf-8'))
Q=json.loads((HERE/'quantitative_inputs.json').read_text(encoding='utf-8'))
M=json.loads((HERE/'methodology_references.json').read_text(encoding='utf-8'))
def write_csv(name,cols,rows):
    with (OUT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f);w.writerow(cols);w.writerows(rows)
def query(name,sql,args=()):
    cur=db.execute(sql,args); rows=cur.fetchall();write_csv(name,[c[0] for c in cur.description],rows);return rows
# Construct the bibliographic corpus and relation associations in an in-memory SQLite database.
with sqlite3.connect(':memory:') as db:
    db.executescript('''CREATE TABLE corpus(id TEXT PRIMARY KEY,reference INTEGER UNIQUE,provenance TEXT,citation TEXT,locator TEXT UNIQUE,scope TEXT,thematic_group TEXT);
    CREATE TABLE associations(record_id TEXT, relation TEXT, kind TEXT,PRIMARY KEY(record_id,relation,kind),FOREIGN KEY(record_id) REFERENCES corpus(id));''')
    db.executemany('INSERT INTO corpus VALUES(?,?,?,?,?,?,?)',[(r['id'],r['reference'],r['provenance'],r['citation'],r['locator'],r['scope'],r['group']) for r in R])
    db.executemany('INSERT INTO associations VALUES(?,?,?)',[(r['id'],s,k) for r in R for k in ('D','C') for s in r[k]])
    identity=query('Q1_corpus_identity.csv','SELECT id, locator FROM corpus ORDER BY id')
    citations=query('Q2_citations.csv','SELECT id, reference FROM corpus WHERE reference IS NOT NULL ORDER BY reference')
    assert len(identity)==84 and len(citations)==70
    assert len(M)==3 and {r['reference'] for r in M}=={9,10,11}
    assert not ({r['locator'].lower() for r in M}&{r['locator'].lower() for r in R})
    assert sorted([r[1] for r in citations]+[r['reference'] for r in M])==list(range(1,74))
    write_csv('Q2_design_methodology.csv',['id','reference','citation','locator','role'],[(r['id'],r['reference'],r['citation'],r['locator'],r['role']) for r in sorted(M,key=lambda r:r['reference'])])
    groups=[x[0] for x in db.execute('SELECT DISTINCT thematic_group FROM corpus ORDER BY thematic_group')]
    assert len(groups)==8
    for g in groups:query('Q3_'+g.replace('/','_')+'.csv','SELECT id,citation FROM corpus WHERE thematic_group = ? ORDER BY id',(g,))
    query('Q4_provenance.csv','SELECT provenance, COUNT(*) AS n FROM corpus GROUP BY provenance ORDER BY provenance')
    for rel in range(1,8):
        for k in ['D','C']:query(f'Q5_R{rel}_{k}.csv','SELECT record_id, relation, kind FROM associations WHERE relation = ? AND kind = ? ORDER BY record_id',(f'R{rel}',k))
    loc=[(r[0],('https://doi.org/'+r[1] if r[1].startswith('10.') else r[1])) for r in identity]
    write_csv('Q6_source_locators.csv',['id','url'],loc)
# Calculate relation frequencies and classification-dimension coverage.
rels=[f'R{i}' for i in range(1,8)]
D=[sum(s in r['D'] for r in R) for s in rels]; C=[sum(s in r['C'] for r in R) for s in rels]
assert D==[14,26,24,31,6,15,5] and C==[24,8,10,5,28,16,1]
assert sum(bool(r['D']) for r in R)==70 and sum(bool(r['C']) and not r['D'] for r in R)==9
assert sum(bool(r['D']) and r['reference'] is not None for r in R)==59
coverage={k:sum(r['dimensions'][k] not in ('—','-','') for r in R if r['group']!='Reporting') for k in 'MFANHPS'}
assert coverage=={'M':82,'F':82,'A':82,'N':82,'H':66,'P':69,'S':50},coverage
write_csv('relation_distribution.csv',['group','n']+rels,[(g,sum(r['group']==g for r in R),*[sum(s in r['D'] for r in R if r['group']==g) for s in rels]) for g in groups]+[('Total',len(R),*D)])
write_csv('relation_totals.csv',['relation','D','C'],zip(rels,D,C))
# Calculate comparisons C01–C13 from the source values in Table S5.
pct=lambda old,new:100*(new/old-1)
x=Q['C01']; result={'C01':{'LE_reduction_at_max_percent':-pct(x['general_LE'],x['fixed_LE_max']),'LE_reduction_at_min_percent':-pct(x['general_LE'],x['fixed_LE_min']),'minimum_frequency_change_percent':pct(x['general_MHz'],x['fixed_min_MHz'])}}
x=Q['C02'];result['C02']={k:[pct(a,b) for a,b in zip(x['pipeline'],x[k])] for k in ('combinational','sequential')}
x=Q['C03'];result['C03']={'LUT_reduction_percent':x['LUT_reduction_percent'],'MSE_ratio':10**(x['PSNR_loss_dB']/10)}
x=Q['C04'];result['C04']={'core_factor':x['cores'][1]/x['cores'][0],'cyclone_II_frequency_change_percent':pct(*x['cyclone_II_MHz']),'cyclone_IV_frequency_change_percent':pct(*x['cyclone_IV_MHz']),'cyclone_IV_resource_change_pp':x['cyclone_IV_resource_percent'][1]-x['cyclone_IV_resource_percent'][0]}
x=Q['C05'];result['C05']={g:[a/b for a,b in zip(x['cpu_ms'],x[g])] for g in ('pascal_ms','kepler_ms')}
x=Q['C06'];transfer=x['load_cycles']+x['store_cycles'];assert transfer+x['arithmetic_cycles']==x['total_cycles'];result['C06']={'transfer_cycles':transfer,'transfer_percent':100*transfer/x['total_cycles'],'arithmetic_only_speedup_bound':x['total_cycles']/transfer}
x=Q['C07'];result['C07']={'addition_cycle_reduction_percent':-pct(x['matrix_pointwise'],x['matrix_addition']),'matrix_speedup':x['matrix_software']/x['matrix_addition'],'decapsulation_speedup':x['decapsulation'][0]/x['decapsulation'][1]}
x=Q['C08'];cyc=1-x['cycle_reduction_percent']/100;access=1-x['access_reduction_percent']/100;result['C08']={'cycle_ratio':cyc,'access_ratio':access,'speedup':1/cyc,'accesses_per_cycle_ratio':access/cyc,'accesses_per_cycle_change_percent':100*(access/cyc-1)}
x=Q['C09'];result['C09']={'earlier_us':x['cycles']/x['earlier_MHz'],'protected_us':x['cycles']/x['protected_MHz'],'time_ratio':x['earlier_MHz']/x['protected_MHz'],'BRAM_ratio':x['protected_BRAM']/x['earlier_BRAM'],'LUT_change_percent':pct(x['earlier_LUT'],x['protected_LUT']),'FF_change_percent':pct(x['earlier_FF'],x['protected_FF'])}
x=Q['C10'];result['C10']={'speedup':x['baseline_h']/x['alternative_h'],'time_reduction_percent':-pct(x['baseline_h'],x['alternative_h'])}
x=Q['C11'];result['C11']={'energy_pJ_per_sample':x['power_mW']*1e-3/(x['rate_Msamples_s']*1e6)*1e12}
x=Q['C12'];period=1000*x['samples']/x['sampling_Hz'];result['C12']={'frame_ms':period,'insertion_fraction_percent':100*x['insert_ms']/period,'extraction_fraction_percent':100*x['extract_ms']/period,'insertion_margin_ms':period-x['insert_ms'],'extraction_margin_ms':period-x['extract_ms']}
x=Q['C13'];result['C13']={'energy_mJ_per_frame':1000*x['power_W']/x['frames_s']}
# Scenario A: evaluate the C02 architectures against resource and clock constraints.
x=Q['C02'];A={k:{'resources':v[:2],'frequency_MHz':v[2],'feasible':v[0]<=350 and v[1]<=300 and v[2]>=170} for k,v in x.items()};assert [k for k,v in A.items() if v['feasible']]==['sequential']
# Scenario C: derive nominal timing and resource margins for the protected architecture.
x=Q['C09'];prot=result['C09']['protected_us'];Cscenario={'protected_nominal_time_us':prot,'earlier_nominal_time_us':result['C09']['earlier_us'],'clock_required_for_8_us_MHz':x['cycles']/8,'clock_required_for_6_us_MHz':x['cycles']/6,'protected_time_margin_us':8-prot,'protected_clock_margin_MHz':x['protected_MHz']-x['cycles']/8,'protected_LUT_margin':600-x['protected_LUT'],'protected_FF_margin':700-x['protected_FF'],'protected_BRAM_margin':20-x['protected_BRAM']}
# Scenario B: execute the transform-scheduling verification in Listing S1.
cp=subprocess.run([sys.executable,str(HERE/'verify_transform_schedule.py')],capture_output=True,text=True,check=True)
assert 'WHT 256 basis vectors match exactly' in cp.stdout and 'NTT 256 basis vectors match exactly' in cp.stdout
(OUT/'transform_schedule_output.txt').write_text(cp.stdout,encoding='utf-8')
(OUT/'quantitative_results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
(OUT/'scenario_results.json').write_text(json.dumps({'A':A,'C':Cscenario},indent=2),encoding='utf-8')
summary={'bibliographic_records':len(R),'manuscript_references':len(citations)+len(M),'cited_corpus_records':len(citations),'design_methodology_references':len(M),'mechanism_records':sum(bool(r['D']) for r in R),'context_only_records':sum(not r['D'] and bool(r['C']) for r in R),'D_associations':sum(D),'C_associations':sum(C),'D_per_relation':D,'C_per_relation':C,'dimension_coverage':coverage,'quantitative_comparisons':len(result),'transform_basis_comparisons':512,'scenario_A_feasible':'sequential'}
(OUT/'reproduction_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8');print(json.dumps(summary,indent=2))
