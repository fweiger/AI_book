"""AI_book #83: historical transition, selected source-table observations.
Census Historical Statistics 1949, chapter M, p242, M1–13 (billion current USD).
Lipsey NBER w2240, printed p10, Lewis 1938 (million current USD).
BoE unpublished war history Part II ch IV, p405 summary (million GBP).
The different US series are not spliced. Trade CSV is cached from OWID.
"""
import csv,pathlib,math
p=pathlib.Path('ai_book_83_trade_20261206')
# year: total net, long-term net, short-term net, gross investments abroad, gross foreign investment in US
us={1914:(-3.7,-3.2,-.5,3.5,7.2),1919:(3.7,4,-.3,7,3.3),1924:(7,7.1,-.1,10.9,3.9),1927:(7.2,8.8,-1.6,13.8,6.6),1930:(8.8,9.5,-.7,17.2,8.4),1931:(12.1,12.3,-.2,15.9,3.8),1935:(7.1,7.5,-.4,13.5,6.4),1940:(-1.3,3.1,-4.4,12.3,13.6),1945:(-.9,6.3,-7.2,16.8,17.7)}
for y,(n,l,s,a,b) in us.items():
 assert abs(n-(a-b))<.11 and abs(n-(l+s))<.11
 print('US',y,n,l,s,a,b)
# Lipsey alternate estimates, incl intergovernmental credit separately
a0,l0,a1,l1,g=3514,7200,6956,3985,9591
assert a0-l0==-3686 and a1-l1==2971 and a1-l1+g==12562
print('LIPSEY',a0-l0,a1-l1,a1-l1+g,'private change',a1-l1-(a0-l0))
uk={'deficit':4744,'reserve_draw':187,'asset_realisation':1120,'new_external_liabilities':3251,'misc':186}
assert sum(v for k,v in uk.items() if k!='deficit')==uk['deficit']
print('UK financing',[(k,v,round(v/uk['deficit']*100,4)) for k,v in uk.items() if k!='deficit'])
print('IMF quota US/UK',2750/1300)
trade={int(r['Year']):float(r['Trade volume index']) for r in csv.DictReader(open(p/'volume.csv')) if r['Entity']=='World' and r['Trade volume index']}
for a,b in [(1913,1924),(1913,1929),(1929,1933),(1913,1938),(1913,1950),(1950,1958)]:
 print('TRADE',a,b,trade[a],trade[b],round(100*(trade[b]/trade[a]-1),4))
print('PASS arithmetic; transcribed observations, no interpolation')
