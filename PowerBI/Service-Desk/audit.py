"""Independent static checks for the portfolio project and source snapshot."""
from pathlib import Path
from collections import Counter, defaultdict
import base64, csv, json, re, statistics, zlib
root=Path(__file__).resolve().parent
data=root/'data'
def csvr(n):
 with (data/(n+'.csv')).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
rows=csvr('tickets_model'); raw=csvr('tickets')
resolved=[r for r in rows if r['Status']=='Resolved']
miss=[r for r in resolved if r['SLA_Met']=='False']
strict=[r for r in resolved if r['First_Contact_Flag']=='Yes' and r['Interactions']=='1' and r['Reopened']=='No' and r['Escalated']=='No']
backlog=[r for r in rows if r['Status'] in ('Open','Pending') and int(r['Age_Days_Snapshot'])>7]
reopened=[r for r in resolved if r['Reopened']=='Yes']
escalated=[r for r in rows if r['Escalated']=='Yes']
assert len(rows)==len(raw)==len({r['Ticket_ID'] for r in rows})==10000
assert Counter(r['Status'] for r in rows)=={'Resolved':9260,'Pending':445,'Open':295}
assert (len(miss),len(strict),len(backlog),len(reopened),len(escalated))==(1412,3953,740,402,1843)
assert all(r['Breach_Reason'] for r in miss)
assert sum(float(r['Resolution_Time_Hours']) <= float(r['SLA_Target_Hours']) for r in rows)==8487
assert sum(int(r['Monthly_Value_NGN']) for r in csvr('clients'))==139587007
m=root/'Service Desk.SemanticModel'/'definition'
sources={t.stem:t.read_text(encoding='utf-8-sig') for t in (m/'tables').glob('*.tmdl')}
for name in ('calendar','clients','engineers','tickets'):
 s=sources[name]; start=s.index('Text.Combine({'); stop=s.index('}, "")',start)
 got=zlib.decompress(base64.b64decode(''.join(re.findall('"([A-Za-z0-9+/=]+)"',s[start:stop]))),-15)
 assert got==(data/(('tickets_model' if name=='tickets' else name)+'.csv')).read_bytes()
 assert 'File.Contents(' not in s
 assert '\\Users\\' not in s
 assert 'https://' not in s
assert 'crossFilteringBehavior: bothDirections' not in (m/'relationships.tmdl').read_text()
def get(f):return json.loads(f.read_text(encoding='utf-8-sig'))
p=root/'Service Desk.Report'
assert (root/get(root/'Service Desk.pbip')['artifacts'][0]['report']['path']).resolve()==p.resolve()
assert (p/get(p/'definition.pbir')['datasetReference']['byPath']['path']).resolve()==m.parent.resolve()
pages=p/'definition'/'pages'; order=get(pages/'pages.json')['pageOrder']
assert len(set(order))==4
assert [get(pages/u/'page.json')['displayName'] for u in order]==['Executive Overview','Service Performance','Client Insight','Engineer Performance']
vc=0
for u in order:
 d=pages/u; page=get(d/'page.json')
 for v in d.glob('visuals/*/visual.json'):
  x=get(v); vc+=1; assert x['name']==v.parent.name
  pos=x['position']; assert pos['x']+pos['width']<=page['width'] and pos['y']+pos['height']<=page['height']
  vi=x['visual']; q=vi.get('query',{}).get('queryState',{})
  for vlist in q.values():
   for pr in vlist['projections']:
    ((kind,f),)=pr['field'].items()
    entity=f['Expression']['SourceRef']['Entity']; prop=f['Property']
    assert (f"\t{kind.lower()} '{prop}'" in sources[entity] or re.search(r'^\t'+kind.lower()+' '+re.escape(prop)+r'(?:\s|$)',sources[entity],re.M)),(u,entity,prop)
  if vi['visualType']=='actionButton':
   target=vi['visualContainerObjects']['visualLink'][0]['properties']['navigationSection']['expr']['Literal']['Value'].strip("'")
   assert target in order
month=defaultdict(list)
for t in resolved:month[t['Open_Date'][:7]].append(t)
levels={k:sum(t['SLA_Met']=='True' for t in v)/len(v) for k,v in sorted(month.items())}
high=[t for t in resolved if t['Priority']=='High']
ratings=[float(r['Satisfaction_Score']) for r in resolved if r['Satisfaction_Score']]
audit={
 'pages':len(order),'native_visual_definitions':vc,'ticket_rows':len(rows),'resolved':len(resolved),
 'sla_eligible':len(resolved),'sla_met':len(resolved)-len(miss),'sla_misses':len(miss),
 'sla_attainment':(len(resolved)-len(miss))/len(resolved),'scenario_target':.9,
 'months_reaching_target':sum(x>=.9 for x in levels.values()),'cohort_month_count':len(levels),
 'high_priority_resolved':len(high),'high_priority_misses':sum(t['SLA_Met']=='False' for t in high),
 'strict_fcr_count':len(strict),'reopened_resolved':len(reopened),'escalated_all':len(escalated),
 'mean_resolution_hours':statistics.mean(float(r['Resolution_Time_Hours']) for r in resolved),
 'rated_resolved':len(ratings),'mean_satisfaction_resolved':statistics.mean(ratings),
 'backlog_over_7_days':len(backlog),'monthly_contract_value_ngn':139587007
}
(root/'Data checks.json').write_text(json.dumps(audit,indent=2)+'\n')
print(json.dumps(audit,indent=2))
