"""Independent decimal-cents reconciliation; no Power BI runtime required."""
from pathlib import Path
from decimal import Decimal as D
from datetime import date,timedelta
import csv,collections,json
ROOT=Path(__file__).resolve().parents[1]
def read(n):
 with (ROOT/(n+'.csv')).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
I,P,C,U,T=map(read,['fact_invoice','fact_payment','fact_credit_note','dim_customer','dim_calendar'])
dateparse=date.fromisoformat
last=date(2026,12,3);first=date(2024,1,1);zero=D(0)
for rows,key in [(I,'Invoice Number'),(P,'Payment ID'),(C,'Credit Note Number'),(U,'Customer ID'),(T,'Date')]:assert len(rows)==len({x[key] for x in rows}),key
inv={x['Invoice Number']:x for x in I};cust={x['Customer ID']:x for x in U}
assert all(x['Customer ID'] in cust for x in I)
assert all(x['Invoice Number'] in inv for x in P+C)
assert all(dateparse(x['Due Date'])>=dateparse(x['Invoice Date']) for x in I)
assert all(dateparse(x['Payment Date'])>=dateparse(inv[x['Invoice Number']]['Invoice Date']) for x in P)
assert all(dateparse(x['Credit Note Date'])>=dateparse(inv[x['Invoice Number']]['Invoice Date']) for x in C)
assert all(dateparse(x['Invoice Date'])<=last for x in I)
assert all(dateparse(x['Payment Date'])<=last for x in P)
assert all(dateparse(x['Credit Note Date'])<=last for x in C)
invoice=[(x['Invoice Number'],x['Customer ID'],dateparse(x['Invoice Date']),dateparse(x['Due Date']),D(x['Invoice Amount'])) for x in I]
payment=[(x['Invoice Number'],dateparse(x['Payment Date']),D(x['Payment Amount'])) for x in P]
credit=[(x['Invoice Number'],dateparse(x['Credit Note Date']),D(x['Credit Note Amount'])) for x in C]
def snapshot(d,subset=None):
 p=collections.defaultdict(lambda:zero);c=collections.defaultdict(lambda:zero)
 for k,dt,a in payment:
  if dt<=d:p[k]+=a
 for k,dt,a in credit:
  if dt<=d:c[k]+=a
 totals=collections.defaultdict(lambda:zero);buckets=collections.defaultdict(lambda:zero);accounts=collections.defaultdict(lambda:[zero,zero,0])
 for k,u,issued,due,g in invoice:
  if issued>d or (subset is not None and u not in subset):continue
  n=g+c[k]-p[k];assert n>=0,(d,k,n)
  totals['gross']+=g;totals['cash']+=p[k];totals['credits']+=c[k];totals['net']+=n
  if d-timedelta(days=90)<issued<=d:totals['last90']+=g
  a=accounts[u];a[0]+=n
  if n>D('.005'):
   totals['open_count']+=1;totals['open_gross']+=g;totals['open_cash']+=p[k];totals['open_credits']+=c[k];totals['open_net']+=n
   age=(d-due).days;buckets['Current' if age<=0 else '1-30' if age<=30 else '31-60' if age<=60 else '61-90' if age<=90 else '90+']+=n
   if age>0:totals['overdue']+=n;a[1]+=n;a[2]=max(a[2],age)
   if age>365:totals['writeoff']+=n
 assert totals['gross']+totals['credits']-totals['cash']==totals['net']
 assert totals['open_gross']+totals['open_credits']-totals['open_cash']==totals['open_net']==totals['net']
 assert sum(buckets.values(),zero)==totals['net']
 totals['severe_aging']=buckets['90+']
 totals['severe_share']=totals['severe_aging']/totals['overdue'] if totals['overdue'] else None
 totals['top5_overdue']=sum(sorted((v[1] for v in accounts.values()),reverse=True)[:5],zero)
 totals['top5_share']=totals['top5_overdue']/totals['overdue'] if totals['overdue'] else None
 assert zero<=totals['severe_aging']<=totals['overdue']
 assert zero<=totals['top5_overdue']<=totals['overdue']
 totals['overlimit']=sum(v[0]>D(cust[k]['Credit Limit']) for k,v in accounts.items())
 es=[v for v in accounts.values() if v[1]>=50000 and v[2]>60]
 totals['escalation_count']=len(es);totals['escalation_amount']=sum((v[1] for v in es),zero)
 totals['dso']=totals['net']/totals['last90']*90 if totals['last90'] else None
 return totals
def reconcile(d,subset=None):
 t=snapshot(d,subset);start=d.replace(day=1);o=snapshot(start-timedelta(days=1),subset)
 gross=t['gross']-o['gross'];cash=t['cash']-o['cash'];credits=t['credits']-o['credits'];diff=o['net']+gross+credits-cash-t['net']
 assert diff==0
 return t,dict(cash_recovery_proxy=cash/(o['net']+gross+credits) if o['net']+gross+credits else None,opening=o['net'],gross=gross,credits=credits,cash=cash,closing=t['net'],difference=diff)
dates=[first,date(2024,6,30),date(2024,12,31),date(2025,6,30),date(2025,12,31),date(2026,6,30),date(2026,11,30),last]
result=[]
for dt in dates:
 t,control=reconcile(dt);result.append({'date':dt.isoformat(),'metrics':{k:str(v) for k,v in t.items()},'control':{k:str(v) for k,v in control.items()}})
for risk in ('High','Medium','Low'):
 subset={k for k,v in cust.items() if v['Risk Rating']==risk}
 for dt in dates:reconcile(dt,subset)
for industry in {v['Industry'] for v in U}:
 reconcile(last,{k for k,v in cust.items() if v['Industry']==industry})
for rep in {v['Sales Rep'] for v in U}:
 reconcile(last,{k for k,v in cust.items() if v['Sales Rep']==rep})
for k in cust:reconcile(last,{k})
t,control=reconcile(last)
expected={'net':D('4586238.50'),'overdue':D('1663457.10'),'writeoff':D('272952.57'),'overlimit':18,'escalation_count':8,'open_count':1059,'open_gross':D('4945695.66'),'open_cash':D('313735.19'),'open_credits':D('-45721.97')}
for k,v in expected.items():assert t[k]==v,(k,t[k],v)
assert round(t['dso'],2)==D('50.18')
assert round(t['escalation_amount']/t['overdue']*100,2)==D('52.10')
out=ROOT/'enhancements'/'validation-final.json';out.write_text(json.dumps(result,indent=2)+'\n')
print('PASS: source integrity; 8 dates; 24 risk/date combinations; all industries, reps and 150 customer selections at default date.')
print('Default as-of metrics:',dict(t))
print('Month-to-date reconciliation:',control)
print(out)
