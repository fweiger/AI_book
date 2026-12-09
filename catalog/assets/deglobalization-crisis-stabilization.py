"""AI_book #83: historical real import demand and crisis finance.
BoE A35 column L (cached official XLSX); BEA IMPGSCA annual table (FRED
2026-04-09 release, manually transcribed after CSV timeout).
No cross-currency level comparison. Standard library only.
"""
import csv,pathlib,zipfile,xml.etree.ElementTree as E,re,hashlib,math
p=pathlib.Path('ai_book_83_trade_20261206')
raw=p/'crisis_boe.xlsx'
print('BOE',raw.stat().st_size,hashlib.sha256(raw.read_bytes()).hexdigest())
ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
uk={}
with zipfile.ZipFile(raw) as z:
 shared=[''.join(x.itertext()) for x in E.fromstring(z.read('xl/sharedStrings.xml'))]
 for _,row in E.iterparse(z.open('xl/worksheets/sheet48.xml'),events=['end']):
  if not row.tag.endswith('}row'):continue
  d={}
  for c in row.findall('s:c',ns):
   v=c.findtext('s:v',namespaces=ns)
   if v is not None and c.attrib.get('t')=='s':v=shared[int(v)]
   if v is not None:d[re.sub('[0-9]','',c.attrib['r'])]=v
  if row.attrib['r']=='4':assert 'Total UK imports of goods and services' in d['L']
  if d.get('A','').isdigit() and 1929<=int(d['A'])<=1958:
   y=int(d['A']);assert y not in uk
   uk[y]=float(d['L'])
  row.clear()
us=dict(zip(range(1929,1959),[51.857,45.108,39.347,32.647,34.011,34.748,45.526,45.002,50.641,39.361,41.336,42.337,52.056,47.265,59.596,62.372,66.320,54.967,52.189,60.897,58.744,69.433,72.160,78.511,85.891,81.656,91.495,98.923,103.076,107.973]))
assert set(uk)==set(us)==set(range(1929,1959))
assert all(math.isfinite(x) and x>0 for d in [uk,us] for x in d.values())
with (p/'crisis_imports_derived.csv').open('w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['year','uk_real_imports','us_real_imports','uk_1929_100','us_1929_100'])
 for y in us:
  w.writerow([y,uk[y],us[y],100*uk[y]/uk[1929],100*us[y]/us[1929]])
  print(y,round(100*uk[y]/uk[1929],3),round(100*us[y]/us[1929],3))
for name,d in [('UK',uk),('US',us)]:
 lo=min(range(1929,1934),key=d.get)
 recovery=next(y for y in range(lo+1,1959) if d[y]>=d[1929])
 print(name,'trough',lo,'drawdown',100*(d[lo]/d[1929]-1),'recovery',recovery,'1933 vs 1929',100*(d[1933]/d[1929]-1),'1948-1958',100*(d[1958]/d[1948]-1),'1958/1929',d[1958]/d[1929])
# FRBNY 1931 report: British gold reserves and credit commitments, nominal USD millions.
print('1931 gold reserve drawdown',160/810*100,'credit vs gold loss',250/160)
# CRS R45079 Table 3, nominal USD billions. Counterpart funds not additive.
grant,loan,guarantee=11.70,1.14,.03
assert abs(11.11+.56+.03-grant)<1e-9
print('ERP total by type',grant+loan+guarantee,'grant_share',100*grant/(grant+loan+guarantee),'loan_share',100*loan/(grant+loan+guarantee))
print('PASS historical series arithmetic; not causal')
