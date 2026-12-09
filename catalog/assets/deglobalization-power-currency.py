"""Reproduce GDP comparisons and revised IMF COFER shares for AI_book #83.
Run from isolated work directory. Cache exact responses; no imputation.
"""
import urllib.request, pathlib, csv, json, hashlib, math
P=pathlib.Path('ai_book_83_trade_20261206');P.mkdir(exist_ok=True)
sources={
'mpd.csv':'https://ourworldindata.org/grapher/gdp-maddison-project-database.csv?v=1&csvType=full&useColumnShortNames=false',
'nominal.json':'https://api.worldbank.org/v2/country/CHN;USA/indicator/NY.GDP.MKTP.CD?format=json&date=2008:2025&per_page=100',
'ppp.json':'https://api.worldbank.org/v2/country/CHN;USA/indicator/NY.GDP.MKTP.PP.CD?format=json&date=2008:2025&per_page=100',
'cofer_sample.csv':'https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/COFER/7.0.1/*.*.*.*.Q?startPeriod=2026-Q2&endPeriod=2026-Q2'}
def load(k):
 p=P/('power_'+k)
 if not p.exists():
  req=urllib.request.Request(sources[k],headers={'Accept':'application/json' if k.endswith('json') else 'text/csv','User-Agent':'Mozilla/5.0'})
  p.write_bytes(urllib.request.urlopen(req,timeout=30).read())
 raw=p.read_bytes();print('SOURCE',k,len(raw),hashlib.sha256(raw).hexdigest());return raw.decode('utf-8-sig')
d={}
for r in csv.DictReader(load('mpd.csv').splitlines()):
 if r['Code'] in ['USA','GBR','CHN']:
  k=(r['Code'],int(r['Year']));assert k not in d
  v=float(r['GDP']);assert v>0 and math.isfinite(v);d[k]=v
for a,b,lo,hi in [('USA','GBR',1850,1950),('CHN','USA',1990,2022)]:
 s={y:d[a,y]/d[b,y] for y in range(lo,hi+1)}
 print('MPD',a,b,'years',len(s),'first ratio >=1',next(y for y in s if s[y]>=1))
 with (P/('power_mpd_'+a+'_'+b+'.csv')).open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['year','gdp_ratio']);w.writerows(s.items())
for name,ind in [('nominal','NY.GDP.MKTP.CD'),('ppp','NY.GDP.MKTP.PP.CD')]:
 j=json.loads(load(name+'.json'));r=j[1]
 assert len(r)==36 and all(x['indicator']['id']==ind and x['value']>0 for x in r)
 a={(x['countryiso3code'],int(x['date'])):x['value'] for x in r};assert len(a)==36
 print('WDI',name,'2025',a['CHN',2025],a['USA',2025],a['CHN',2025]/a['USA',2025])
 with (P/('power_wdi_'+name+'.csv')).open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['year','chn','usa','ratio'])
  for y in range(2008,2026):w.writerow([y,a['CHN',y],a['USA',y],a['CHN',y]/a['USA',y]])
c={}
rs=list(csv.DictReader(load('cofer_sample.csv').splitlines()))
for r in rs:
 if r['COUNTRY']=='G001' and r['INDICATOR']=='AFXRA' and r['TYPE_OF_TRANSFORMATION']=='SHRO_PT' and r['TIME_PERIOD'] and r['OBS_VALUE']:
  k=(r['FXR_CURRENCY'],r['TIME_PERIOD']);assert k not in c and r['FREQUENCY']=='Q'
  v=float(r['OBS_VALUE']);assert 0<=v<=100 and math.isfinite(v);c[k]=v
quarters=[f'{y}-Q{q}' for y in range(2000,2027) for q in range(1,5) if (y,q)<=(2026,2)]
for t in quarters:
 assert all((k,t) in c for k in ['CI_USD','CI_EUR','CI_GBP','CI_T'])
 assert abs(sum(v for (k,tt),v in c.items() if tt==t and k!='CI_T')-100)<0.001
 assert ('CI_CNY',t) in c if t>='2016-Q4' else ('CI_CNY',t) not in c
assert round(c['CI_USD','2026-Q2'],2)==56.70 and round(c['CI_CNY','2026-Q2'],2)==2.11
with (P/'power_cofer_derived.csv').open('w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['quarter','usd','cny','eur','gbp','others_ex_usd_cny'])
 for t in quarters:
  u,r,e,g=[c.get((k,t)) for k in ['CI_USD','CI_CNY','CI_EUR','CI_GBP']]
  w.writerow([t,u,r,e,g,None if r is None else 100-u-r])
print('COFER',len(quarters),'quarters',len(c),'share rows', 'sum check PASS')
for t in ['2008-Q4','2016-Q4','2021-Q4','2026-Q2']:print(t,{k:round(c[k,t],4) for k in ['CI_USD','CI_CNY','CI_EUR','CI_GBP'] if (k,t) in c})
