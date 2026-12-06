"""OECD TiVA 2026 (1.2), US final demand and import VA routes.
Run in an isolated working directory. Cached responses preserve snapshot.
"""
import urllib.request, pathlib, csv, hashlib, math
P=pathlib.Path('ai_book_83_trade_20261206');P.mkdir(exist_ok=True)
BASE='https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,'
QUERIES={
'share':'DSD_TIVA_MAINSH@DF_MAINSH,1.2/FD_VA_SH.USA._T.CHN..A',
'level':'DSD_TIVA_MAINLV@DF_MAINLV,1.2/FFD_DVA.CHN._T.USA..A',
'fdva':'DSD_TIVA_FDVA@DF_FDVA,1.2/.CHN._T.USA._T..A',
'foreign':'DSD_TIVA_MAINSH@DF_MAINSH,1.2/FD_VA_SH.USA._T.D+F..A',
'reverse':'DSD_TIVA_MAINSH@DF_MAINSH,1.2/FD_VA_SH.CHN._T.USA..A',
'import_total':'DSD_TIVA_MAINLV@DF_MAINLV,1.2/IMGR.USA._T.W..A',
'import_partner':'DSD_TIVA_MAINLV@DF_MAINLV,1.2/IMGR.USA._T.CHN+MEX+VNM..A',
'import_routes':'DSD_TIVA_IMGRVA@DF_IMGRVA,1.2/.USA.CHN.CHN+MEX+VNM+W._T..A'}
def load(n):
 p=P/('tiva_'+n+'.csv')
 if not p.exists():
  req=urllib.request.Request(BASE+QUERIES[n]+'?startPeriod=2008&endPeriod=2024',headers={'Accept':'text/csv;version=2.0','User-Agent':'Mozilla/5.0'})
  p.write_bytes(urllib.request.urlopen(req,timeout=25).read())
 raw=p.read_bytes();print('SOURCE',n,len(raw),hashlib.sha256(raw).hexdigest())
 return list(csv.DictReader(raw.decode('utf-8-sig').splitlines()))
data={n:load(n) for n in QUERIES}
def series(n,match,unit='USD',mult='6'):
 rows=[r for r in data[n] if all(r[k]==v for k,v in match.items())]
 assert all(r['DATAFLOW'].endswith('(1.2)') and r['UNIT_MEASURE']==unit and r['UNIT_MULT']==mult and r['FREQ']=='A' and math.isfinite(float(r['OBS_VALUE'])) for r in rows)
 d={int(r['TIME_PERIOD']):float(r['OBS_VALUE']) for r in rows}
 assert len(d)==len(rows)
 return d
s=series('share',{'REF_AREA':'USA','COUNTERPART_AREA':'CHN','ACTIVITY':'_T','MEASURE':'FD_VA_SH'},'PT_FD_VA','0')
l=series('level',{'REF_AREA':'CHN','COUNTERPART_AREA':'USA','ACTIVITY':'_T','MEASURE':'FFD_DVA'})
f=series('fdva',{'VALUE_ADDED_SOURCE_AREA':'CHN','FINAL_DEMAND_AREA':'USA','VALUE_ADDED_SOURCE_ACTIVITY':'_T','FINAL_DEMAND_ACTIVITY':'_T','MEASURE':'FDVA'})
d=series('foreign',{'COUNTERPART_AREA':'D','REF_AREA':'USA','ACTIVITY':'_T','MEASURE':'FD_VA_SH'},'PT_FD_VA','0')
rev=series('reverse',{'REF_AREA':'CHN','COUNTERPART_AREA':'USA','ACTIVITY':'_T','MEASURE':'FD_VA_SH'},'PT_FD_VA','0')
w=series('import_total',{'REF_AREA':'USA','COUNTERPART_AREA':'W','MEASURE':'IMGR','ACTIVITY':'_T'})
g={k:series('import_partner',{'REF_AREA':'USA','COUNTERPART_AREA':k,'MEASURE':'IMGR','ACTIVITY':'_T'}) for k in ['CHN','MEX','VNM']}
r={k:series('import_routes',{'IMPORTING_AREA':'USA','VALUE_ADDED_SOURCE_AREA':'CHN','EXPORTING_AREA':k,'EXPORTING_ACTIVITY':'_T','MEASURE':'IMGRVA'}) for k in ['CHN','MEX','VNM','W']}
assert all(set(x)==set(range(2008,2025)) for x in [s,l,d,rev,w,*g.values()])
assert set(f)=={2010,2015,2020,2021,2022,2023,2024}
assert all(abs(l[y]-f[y])<.001 for y in f)
assert all(set(x)==set(f) for x in r.values())
with (P/'tiva_final_demand_derived.csv').open('w',newline='') as fp:
 out=csv.writer(fp);out.writerow(['year','chn_va_share_us_final_demand_pct','chn_va_us_final_demand_usd_mn','chn_share_foreign_va_us_final_demand_pct','us_gross_import_chn_share_pct','usa_va_share_chn_final_demand_pct'])
 for y in sorted(s):
  assert 0<s[y]<100-d[y]<100
  row=[y,s[y],l[y],100*s[y]/(100-d[y]),100*g['CHN'][y]/w[y],rev[y]]
  out.writerow(row);print('ANNUAL',*[round(x,3) for x in row])
with (P/'tiva_import_routes_derived.csv').open('w',newline='') as fp:
 out=csv.writer(fp);out.writerow(['year','direct_chn_va_mn','mex_chn_va_mn','vnm_chn_va_mn','world_chn_va_mn','other_exporters_chn_va_mn','other_share_of_chn_va_pct','mex_import_chn_va_pct','vnm_import_chn_va_pct','chn_va_share_gross_import_pct'])
 for y in sorted(r['W']):
  a,b,c,t=[r[k][y] for k in ['CHN','MEX','VNM','W']]
  assert 0<a+b+c<=t and b<=g['MEX'][y] and c<=g['VNM'][y] and t<=w[y]
  row=[y,a,b,c,t,t-a,100*(t-a)/t,100*b/g['MEX'][y],100*c/g['VNM'][y],100*t/w[y]]
  out.writerow(row);print('ROUTE',*[round(x,3) for x in row])
for a,b in [(2017,2024),(2018,2024),(2022,2024)]:
 print('CHANGE',a,b,'fdshare_pp',round(s[b]-s[a],3),'fdlevel_pct',round(100*(l[b]/l[a]-1),3),'grossshare_pp',round(100*(g['CHN'][b]/w[b]-g['CHN'][a]/w[a]),3))
print('FDVA crosscheck',len(f),'PASS')
