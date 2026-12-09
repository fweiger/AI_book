"""AI_book #83: published historical benchmark tables, no interpolated years.
Bairoch (1982) tables 10/13; WTO WTR 2007 appendix 1/2; WTSR 2018 A4/A5.
Manual transcription of parsed source tables; PDF visual verification pending.
"""
import csv,pathlib
p=pathlib.Path('ai_book_83_trade_20261206')
manufacturing={1860:(19.9,7.2),1880:(22.9,14.7),1900:(18.5,23.6),1913:(13.6,32.0),1928:(9.9,39.3),1938:(10.7,31.4),1953:(8.4,44.7)}
exports={1870:(18.9,7.9),1900:(14.6,14.1),1913:(13.5,12.8),1921:(14,22.4),1929:(10.9,15.8),1932:(10.2,12.5),1938:(10.8,13.5),1948:(11.3,21.6),1953:(9,14.6)}
imports={1870:(22.1,8.9),1900:(21.4,8.2),1913:(16.1,9.1),1921:(17.5,11.9),1929:(15,12.3),1932:(16.2,9.5),1938:(17.1,8.7),1948:(13.4,13),1953:(11,13.9)}
with (p/'public_goods_historical_benchmarks.csv').open('w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['indicator','year','uk_pct','us_pct','us_uk_ratio','us_minus_uk_pp'])
 for name,d in [('manufacturing',manufacturing),('exports',exports),('imports',imports)]:
  assert all(0<a<100 and 0<b<100 and a+b<=100 for a,b in d.values())
  first=next(y for y,(a,b) in d.items() if b>a)
  prev=max(y for y in d if y<first)
  print(name,'first sampled crossing bracket',prev,first)
  for y,(a,b) in d.items():
   w.writerow([name,y,a,b,b/a,b-a])
   print(name,y,a,b,round(b/a,4),round(b-a,2))
# Bairoch world output index, common base UK in 1900=100
for name,a,b in [('UK',13.6,8.4),('US',32,44.7)]:
 print(name,'implied manufacturing real volume 1953/1913',round(3070*b/(933*a),4))
print('PASS arithmetic; not an annual break-point estimate')
