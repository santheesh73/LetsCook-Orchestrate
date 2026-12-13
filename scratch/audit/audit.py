import csv,json,re,sqlite3,zipfile,hashlib,collections
R='/home/user/LetsCook-Orchestrate/'
raw=open(R+'output.csv','rb').read()
hdr='case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale'
print('header ok',raw.split(b'\n')[0].decode()==hdr,'| CRLF',raw.count(b'\r'),'| BOM',raw[:3]==b'\xef\xbb\xbf','| sha',hashlib.sha256(raw).hexdigest()[:16])
rows=list(csv.DictReader(open(R+'output.csv',encoding='utf-8',newline='')))
req={r['case_id']:r for r in csv.DictReader(open(R+'dataset/marketing_requests.csv',encoding='utf-8'))}
print('rows',len(rows),'ids match',[r['case_id'] for r in rows]==list(req),'dups',len(rows)-len({r['case_id'] for r in rows}))
bad=0
for r in rows:
    for c in ('allocations_json','decision_metrics_json','creative_recommendations_json','comparisons_json','evidence_refs_json'):
        v=r[c]
        try: j=json.loads(v)
        except Exception: bad+=1; continue
        if not isinstance(j,list) or any(not isinstance(x,dict) for x in j) or v!=json.dumps(j,separators=(',',':'),ensure_ascii=False) or '\n' in v: bad+=1
print('json cells bad',bad)
D=lambda n:sqlite3.connect(R+f'dataset/{n}.sqlite')
lim=D('ad_limits');cs=D('case_scopes');ads=D('ads')
rec=0;cap=0;elig=0;peer=0;late=0
for r in rows:
    q=req[r['case_id']];al=json.loads(r['allocations_json']);tot=sum(a['allocation_usd'] for a in al)
    if abs(tot+float(r['unallocated_budget_usd'])-float(q['budget_usd']))>0.01: rec+=1
    per={}
    for a in al:
        s=a['scope']['scope_id'];ad=a['ad_variant_id']
        e=cs.execute('select eligible,max_spend_usd from case_scopes where scope_id=? and case_id=?',(s,q['case_id'])).fetchone()
        if not e or e[0]!=1: elig+=1
        per[s]=per.get(s,0)+a['allocation_usd']
        if e and e[1] is not None and per[s]>e[1]+1e-9: cap+=1
        x=ads.execute('select campaign_id,ad_source from ads where ad_id=?',(ad,)).fetchone()
        if not x or x[0]!=q['campaign_id'] or x[1]!='campaign': peer+=1
    for ref in json.loads(r['evidence_refs_json']):
        sid=ref['source_id']
        for t,k,c in (('outcome_reports','report_id','reported_on'),('secondary_reports','report_id','reported_on'),('ad_limits','limit_id','reported_on'),('delivery_report','delivery_id','delivery_date')):
            if sid.split('_')[0]==k.split('_')[0] or False: pass
        m=re.match(r'(outcome-report|secondary-report|ad-limit|delivery)_',sid)
        if m:
            t,k,c={'outcome-report':('outcome_reports','report_id','reported_on'),'secondary-report':('secondary_reports','report_id','reported_on'),'ad-limit':('ad_limits','limit_id','reported_on'),'delivery':('delivery_report','delivery_id','delivery_date')}[m.group(1)]
            d=D(t).execute(f'select {c} from {t} where {k}=?',(sid,)).fetchone()
            if not d or d[0]>q['as_of']: late+=1
print('reconcile fails',rec,'| ineligible funded',elig,'| over scope cap',cap,'| peer/other-campaign ad funded',peer,'| cited ids missing or after as_of',late)
z=zipfile.ZipFile(R+'chat_transcript.zip');print('chat zip',z.namelist(),z.testzip())
c=zipfile.ZipFile(R+'code.zip');n=c.namelist()
print('code.zip files',len(n),'| has README/main/req/eval/usage',all(x in n for x in('README.md','main.py','requirements.txt','evaluation/evaluation.md','evaluation/usage_report.md')),'| junk',[x for x in n if re.search(r'(^|/)(\.env|__pycache__|dataset|output\.csv|scratch|\.git)(/|$)|\.zip$',x)][:3])
ev=open(R+'code/evaluation/evaluation.md',encoding='utf-8').read()
print('evaluation.md case sections',len(re.findall(r'^### case_\d+',ev,re.M)),'| Evidence/Reasoning/Decision',ev.count('**Evidence**'),ev.count('**Reasoning**'),ev.count('**Decision**'))
fl=list(csv.DictReader(open(R+'code/evaluation/flags.csv')));print('flags',collections.Counter((f['stage'],f['reason'][:30]) for f in fl))
ul=open(R+'log.txt',encoding='utf-8').read();ent=re.split(r'\n(?=## \[)',ul)
mal=[e.split('\n')[0][:60] for e in ent if e.startswith('## [') and 'SESSION START' not in e.split('\n')[0] and not all(k in e for k in('User Prompt:','Agent Response Summary:','Actions:','Context:'))]
print('log entries',len(ent),'malformed',len(mal),mal[:3])
