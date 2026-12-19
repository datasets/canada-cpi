# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
a={x['date']:x for x in csv.DictReader(open('data/canada-cpi.csv'))}
y={k:float(v['change_from_year_earlier_pct']) for k,v in a.items() if v['change_from_year_earlier_pct']}
print(a['1914-01']['cpi'], a['2026-11']['cpi'], float(a['2026-11']['cpi'])/float(a['1914-01']['cpi']))
print(max(y.items(),key=lambda t:t[1]), min(y.items(),key=lambda t:t[1]), y['2022-06'], [k for k,v in y.items() if v>=8.1 and k<'2022'][-1], max((v,k) for k,v in y.items() if k[:3]=='198'), y['1931-07'], [k for k,v in y.items() if v<0][-1])
c={(x['date'],x['component']):float(x['cpi']) for x in csv.DictReader(open('data/cpi-components.csv'))}
print({k:round(100*(c[('2026-11',k)]/c[('2019-11',k)]-1),1) for k in ('Food','Shelter','Clothing and footwear')}, round(100*(float(a['2026-11']['cpi'])/float(a['2019-11']['cpi'])-1),1))
PY
```

Expected: 6.0 to 169.3 (28.2 times). Highest 21.6% (1920-06; 1917 months 21.2-21.5%); lowest -17.8% (1921-06); June 2022 8.1%, last month at or above that before 2022: 1983-01; 1980s max 12.9% (1981-07); 1931-07 -12.0%; last negative month 2020 (2020-05). Nov 2019 to Nov 2026: food 34.6%, shelter 31.8%, clothing -0.9%, all items 24.1%.
