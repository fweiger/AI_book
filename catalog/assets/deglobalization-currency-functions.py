"""AI_book #83: Fed public tables and BIS FX turnover. No interpolation.
Fed liabilities composition fails closure; keep source figures provisional.
"""
import urllib.request,pathlib,hashlib,re,html,csv,math
P=pathlib.Path('ai_book_83_trade_20261206');P.mkdir(exist_ok=True)
urls={'fed.html':'https://www.federalreserve.gov/econres/notes/feds-notes/the-international-role-of-the-u-s-dollar-2025-edition-accessible-20250718.htm','bis_global.csv':'https://stats.bis.org/api/v1/data/BIS,WS_DER_OTC_TOV,1.0/A.U.A.B.5J.A.5J.A.TO1+USD+CNY+EUR+GBP+JPY.TO1.A.A.3.C?format=csv','bis_pair.csv':'https://stats.bis.org/api/v1/data/BIS,WS_DER_OTC_TOV,1.0/A.U.A.B.5J.A.5J.A.USD.CNY.A.A.3.C?format=csv'}
def load(k):
 p=P/('currency_'+k)
 if not p.exists():
  p.write_bytes(urllib.request.urlopen(urllib.request.Request(urls[k],headers={'User-Agent':'Mozilla/5.0','Accept':'text/csv' if k.endswith('csv') else 'text/html'}),timeout=20).read())
 raw=p.read_bytes();print('SOURCE',k,len(raw),hashlib.sha256(raw).hexdigest());return raw.decode('utf-8-sig')
tables=[]
for t in re.findall(r'<table\b[^>]*>(.*?)</table>',load('fed.html'),re.S|re.I):
 tables.append([[html.unescape(re.sub('<[^>]*>','',x)).strip() for x in re.findall(r'<t[dh]\b[^>]*>(.*?)</t[dh]>',tr,re.S|re.I)] for tr in re.findall(r'<tr\b[^>]*>(.*?)</tr>',t,re.S|re.I)])
for name,i,a,b in [('payments',9,2010,2024),('claims',10,1999,2024),('liabilities',11,1999,2024),('debt_issuance',12,2005,2024)]:
 t=tables[i];assert t[0][0]=='Year' and t[0][1]=='U.S. dollar'
 d={int(r[0]):[float(v) if v!='NA' else None for v in r[1:]] for r in t[1:]};assert len(d)==len(t)-1 and set(d)==set(range(a,b+1))
 assert all(0<=x<=100 for r in d.values() for x in r if x is not None)
 bad=[(y,round(sum(x for x in r if x is not None)-100,3)) for y,r in d.items() if abs(sum(x for x in r if x is not None)-100)>.35]
 if name!='liabilities':assert not bad
 print('FED',name,'closure',bad or 'PASS',[(y,d[y][0]) for y in [2008,2010,2016,2021,2023,2024] if y in d])
 with (P/('currency_fed_'+name+'.csv')).open('w',newline='') as fp:csv.writer(fp).writerows(t)
def bis(k,leg2):
 d={}
 for r in csv.DictReader(load(k).splitlines()):
  assert r['DER_CPC']=='5J' and r['DER_BASIS']=='C' and r['DER_CURR_LEG2']==leg2 and r['UNIT_MULT']=='6'
  v=float(r['OBS_VALUE'])
  if not math.isfinite(v):continue
  key=(r['DER_CURR_LEG1'],int(r['TIME_PERIOD']));assert key not in d and v>=0;d[key]=v
 return d
d=bis('bis_global.csv','TO1');pairs=bis('bis_pair.csv','CNY')
with (P/'currency_bis_derived.csv').open('w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['year','daily_usd_mn','usd_share','cny_share','eur_share','gbp_share','jpy_share','usd_cny_fraction_of_cny'])
 for y in range(2001,2026,3):
  t=d['TO1',y];v=[100*d[c,y]/t for c in ['USD','CNY','EUR','GBP','JPY']]
  assert all(0<=x<=100 for x in v) and sum(v)<=200.001
  pair=pairs.get(('USD',y));q=None if pair is None else 100*pair/d['CNY',y]
  if q is not None:assert 0<=q<=100.1
  w.writerow([y,t,*v,q])
  print('FX',y,round(t/1e6,6),*[round(x,5) for x in v],'USD/CNY fraction',None if q is None else round(q,5))
print('PASS limited',len(d),len(pairs),'liability closure flagged')
