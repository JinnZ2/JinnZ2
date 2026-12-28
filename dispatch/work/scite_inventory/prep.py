#!/usr/bin/env python3
"""Split S061-S505 into what needs scite and what does not, and rank for a 250-call month.

Stage 0 (no scite, any model with web): resolve NAME_YEAR to an exact DOI; check ARXIV ids exist
and whether a published DOI version exists. Stage 1 (scite, from 2027-01-08 UTC): DOI rows only,
ranked: worst repo status first, then occurrence count. Kind is a lexical rule on the citation text.
Runner split (2026-12-08): NAME_YEAR halves by rank -> KIMI / INDUS; ARXIV -> MANUS; DOI -> GPT_SCITE.
Cross-check: non-DOI rows with rank % 10 == 7 are re-resolved by PERPLEXITY.
Usage: python3 prep.py [--selftest]
"""
import csv, re, sys
RANK = ['NOT_FOUND','UNREACHABLE','UNVERIFIED','UNCONFIRMED','NOT VERIFIED','NOT_CHECKED','EGRESS','CARRIED']
def kind(c):
    if re.search(r'10\.\d{4,9}/\S+', c): return 'DOI'
    if re.search(r'arXiv[: ]?\d{4}\.\d{4,5}', c, re.I): return 'ARXIV'
    return 'NAME_YEAR'
def worst(s):
    idx=[RANK.index(x.strip()) for x in s.split(',') if x.strip() in RANK]
    return min(idx) if idx else len(RANK)
def task(k):
    return {'DOI':'stage1: exact DOI lookup (1 call)',
            'ARXIV':'stage0: confirm id+title on arxiv.org; record published DOI if any (then stage1)',
            'NAME_YEAR':'stage0: resolve to exact DOI+title+venue, quote the repo line it matches'}[k]
def build(rows):
    out=[]
    for r in rows:
        if int(r['id'][1:])<=60: continue
        k=kind(r['citation'])
        out.append(dict(id=r['id'],kind=k,task=task(k),worst_status=RANK[worst(r['statuses'])] if worst(r['statuses'])<len(RANK) else 'OTHER',
                        n=r['n'],citation=r['citation'],first_location=r['first_location']))
    out.sort(key=lambda d:(worst(d['worst_status']) if d['worst_status'] in RANK else len(RANK),-int(d['n']),d['id']))
    for i,d in enumerate(out,1): d['rank']=i
    ny=[d for d in out if d['kind']=='NAME_YEAR']
    for j,d in enumerate(ny): d['runner']='KIMI' if j<(len(ny)+1)//2 else 'INDUS'
    for d in out:
        if d['kind']=='ARXIV': d['runner']='MANUS'
        if d['kind']=='DOI': d['runner']='GPT_SCITE'
        d['crosscheck']='PERPLEXITY' if d['kind']!='DOI' and d['rank']%10==7 else ''
    return out
def selftest():
    ok=[kind('doi 10.1038/s41559-026-03200-4')=='DOI',kind('arXiv:2609.35591')=='ARXIV',
        kind('Turner & Soar 2008')=='NAME_YEAR',worst('CARRIED,NOT_FOUND')==0,worst('weird')==len(RANK)]
    print(f"checks: {len(ok)}   failed: {ok.count(False)}"); return all(ok)
if __name__=='__main__':
    if '--selftest' in sys.argv: sys.exit(0 if selftest() else 1)
    out=build(list(csv.DictReader(open('citations.tsv'),delimiter='\t')))
    cols=['rank','id','kind','runner','crosscheck','worst_status','n','task','citation','first_location']
    with open('prep_queue.tsv','w',newline='') as f:
        w=csv.DictWriter(f,cols,delimiter='\t',extrasaction='ignore'); w.writeheader(); w.writerows(out)
    from collections import Counter
    print(len(out),dict(Counter(d['kind'] for d in out)))
    print('by runner',dict(Counter(d['runner'] for d in out)),'crosscheck',sum(1 for d in out if d['crosscheck']))
    print('DOI rows by worst status',dict(Counter(d['worst_status'] for d in out if d['kind']=='DOI')))
