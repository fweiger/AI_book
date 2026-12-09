"""Reproduce US Census annual goods import shares, 2008–2025.
Run in a separate directory; cache official HTML and record SHA256.
Units: nominal million USD, Census basis, annual totals.
"""
import urllib.request, pathlib, hashlib, re, html, json, math, csv
P=pathlib.Path('ai_book_83_trade_20261206')
P.mkdir(exist_ok=True)
CODES={'world':'0015','China':'5700','Mexico':'2010','Vietnam':'5520','Taiwan':'5830','Canada':'1220'}
def clean(x):
    return html.unescape(re.sub('<[^>]*>','',x)).strip()
data={}
for name,code in CODES.items():
    path=P/('census_'+code+'.html')
    if not path.exists():
        url='https://www.census.gov/foreign-trade/balance/c'+code+'.html'
        path.write_bytes(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read())
    raw=path.read_bytes()
    years={}
    for m in re.finditer(r'<h[234][^>]*>(.*?)</h[234]>\s*(.*?)<table[^>]*>(.*?)</table>',raw.decode('utf-8','replace'),re.S|re.I):
        y=re.search(r'\b(20\d{2})\s*:',clean(m[1]))
        if not y or not 2008<=int(y[1])<=2025:continue
        for tr in re.findall(r'<tr[^>]*>(.*?)</tr>',m[3],re.S|re.I):
            cells=[clean(x) for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',tr,re.S|re.I)]
            if len(cells)>=4 and re.match(r'^TOTAL',cells[0],re.I):
                year=int(y[1])
                assert year not in years
                years[year]=[float(x.replace(',','')) for x in cells[1:4]]
    assert set(years)==set(range(2008,2026)),name
    assert all(all(math.isfinite(x) for x in a) and a[0]>0 and a[1]>0 and abs(a[0]-a[1]-a[2])<0.21 for a in years.values()),name
    data[name]=years
    print(name,len(raw),hashlib.sha256(raw).hexdigest(),len(years))
shares={y:{k:100*data[k][y][1]/data['world'][y][1] for k in CODES if k!='world'} for y in range(2008,2026)}
with (P/'census_import_shares.csv').open('w',newline='') as f:
    w=csv.writer(f); names=list(CODES)[1:]
    w.writerow(['year']+names)
    for y,s in shares.items():w.writerow([y]+[s[k] for k in names])
for a,b in [(2008,2017),(2017,2024),(2017,2025),(2024,2025)]:
    print('CHANGE_PP',a,b,{k:round(shares[b][k]-shares[a][k],4) for k in shares[a]})
print('NOMINAL_IMPORT_CHANGE_2017_2025_PCT',{k:round(100*(data[k][2025][1]/data[k][2017][1]-1),4) for k in CODES})
