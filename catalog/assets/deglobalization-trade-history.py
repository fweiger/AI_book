import csv, pathlib, hashlib, urllib.request, json, math, argparse
from xml.sax.saxutils import escape
P=pathlib.Path('ai_book_83_trade_20261206')
P.mkdir(exist_ok=True)
Q='?v=1&csvType=full&useColumnShortNames=false'
S={'volume':'growth-of-global-trade','openness':'globalization-over-5-centuries'}
def load(name):
 p=P/(name+'.csv')
 if not p.exists():
  url='https://ourworldindata.org/grapher/'+S[name]+'.csv'+Q
  p.write_bytes(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Our World In Data data fetch/1.0'}),timeout=20).read())
 raw=p.read_bytes()
 r=[x for x in csv.DictReader(raw.decode('utf-8-sig').splitlines()) if x['Entity']=='World']
 assert len(r)==len({x['Year'] for x in r})
 return r,hashlib.sha256(raw).hexdigest()
o,oh=load('openness');v,vh=load('volume')
def series(rows,k):return {int(r['Year']):float(r[k]) for r in rows if r[k]}
h=series(o,'Klasing and Milionis (2014)')
m=series(o,'World Bank (WDI)')
p=series(o,'Penn World Table')
q=series(v,'Trade volume index')
assert all(x>0 and math.isfinite(x) for d in [h,m,p,q] for x in d.values())
def path(d,a,b,x0,y0,w,ht,lo,hi,log=False):
 f=math.log10 if log else float
 parts=[];last=None
 for y,z in sorted(d.items()):
  if not a<=y<=b:continue
  x=x0+w*(y-a)/(b-a);yy=y0+ht*(1-(f(z)-f(lo))/(f(hi)-f(lo)))
  parts.append(('M' if last is None or y!=last+1 else 'L')+f'{x:.1f},{yy:.1f}')
  last=y
 return ' '.join(parts)
def text(x,y,t,sz=14,color='#394452',anchor='start'):
 return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{color}" text-anchor="{anchor}">{escape(t)}</text>'
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 720" role="img" aria-label="World trade openness and real merchandise trade volume, 1870–2025">','<rect width="1040" height="720" fill="#fff"/>','<g font-family="Arial,sans-serif">',text(24,33,'Global trade: openness and real volume, 1870–2025',25),text(24,59,'Annual observations; separate sources; no interpolation across missing years',14)]
x0=75;w=920
for i,(title,y0,ht,lo,hi,ticks,log) in enumerate([('A. Trade openness (% of GDP)',95,235,0,70,[0,20,40,60],False),('B. Real merchandise trade (1800 = 1; log scale)',409,230,10,3000,[10,100,1000],True)]):
 out.append(text(24,y0-12,title,17))
 for z in ticks:
  f=math.log10 if log else float
  yy=y0+ht*(1-(f(z)-f(lo))/(f(hi)-f(lo)))
  out.append(f'<path d="M{x0} {yy:.1f}H{x0+w}" stroke="#e1e5ea"/>');out.append(text(x0-10,yy+5,str(z),12,anchor='end'))
 for y in [1870,1914,1945,1970,2008,2025]:
  x=x0+w*(y-1870)/155
  out.append(f'<path d="M{x:.1f} {y0}V{y0+ht}" stroke="#d5d9df" stroke-dasharray="4 4"/>');out.append(text(x,y0+ht+19,str(y),12,anchor='middle'))
 if i==0:
  for d,c in [(h,'#b86542'),(p,'#8294a8'),(m,'#288a79')]:
   out.append(f'<path d="{path(d,1870,2025,x0,y0,w,ht,lo,hi)}" stroke="{c}" stroke-width="2.6" fill="none"/>')
 else:
  out.append(f'<path d="{path(q,1870,2025,x0,y0,w,ht,lo,hi,True)}" stroke="#315e91" stroke-width="2.7" fill="none"/>')
  out.append(text(472,577,'1939–49 missing',13,'#7c8793'))
for x,c,t in [(75,'#b86542','Klasing & Milionis 2014'),(340,'#8294a8','Penn World Table'),(595,'#288a79','World Bank WDI')]:
 out.append(f'<path d="M{x} 370h25" stroke="{c}" stroke-width="3"/>');out.append(text(x+32,375,t,13))
out.extend([text(75,682,'Sources: OWID; Federico & Tena-Junguito (2019); WTO (2026); Klasing & Milionis (2014); PWT; WDI.',12),text(75,701,'Data snapshot retrieved 2026-12-06; historical/modern openness definitions differ.',12),'</g></svg>'])
svg=''.join(out)
(P/'trade-history.svg').write_text(svg)
print(svg)
