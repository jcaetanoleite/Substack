"""Live-vintage alternative to frozen V2 inputs. Run from project directory."""
from pathlib import Path
from io import StringIO
import pandas as pd
import numpy as np
import requests
idx=pd.period_range('2000Q1','2026Q3',freq='Q')
fred={'gov':'NAEXKP03BRQ657S','inv':'NAEXKP04BRQ657S','gdp':'NAEXKP01BRQ657S','rate':'IRSTCI01BRQ156N','fx':'CCUSMA02BRQ618N','us':'FEDFUNDS','oil':'MCOILBRENTEU'}
bcb={'ipca':433,'debt':13762,'deficit':5793,'nominal':5727,'net_debt':4513,'ngdp12':4382,'primary_flow':4649,'nominal_flow':4583,'ngdpq':4380}
raw=Path('data/live_raw'); raw.mkdir(parents=True,exist_ok=True)
out=Path('data/final');out.mkdir(parents=True,exist_ok=True)
d=pd.DataFrame(index=idx)
for k,id in fred.items():
    r=requests.get('https://fred.stlouisfed.org/graph/fredgraph.csv',params={'id':id,'cosd':'2000-01-01'},timeout=90);r.raise_for_status()
    (raw/f'{id}.csv').write_bytes(r.content)
    a=pd.read_csv(StringIO(r.text));a.index=pd.to_datetime(a.iloc[:,0]).dt.to_period('Q');s=pd.to_numeric(a[id],errors='coerce')
    g=s.groupby(level=0);d[k]=(g.mean().where(g.count()==3) if k in ('us','oil') else g.last()).reindex(idx)
for k,id in bcb.items():
    pieces=[]
    for start,end in [('01/01/2000','31/12/2009'),('01/01/2010','31/12/2019'),('01/01/2020','30/09/2026')]:
        url=f'https://api.bcb.gov.br/dados/serie/bcdata.sgs.{id}/dados'
        r=requests.get(url,params={'formato':'json','dataInicial':start,'dataFinal':end},timeout=90)
        r.raise_for_status();(raw/f'{id}_{start[-4:]}.json').write_bytes(r.content)
        a=pd.DataFrame(r.json())
        if not a.empty:
            a.index=pd.to_datetime(a.data,dayfirst=True);pieces.append(pd.to_numeric(a.valor,errors='coerce'))
    if not pieces:continue
    s=pd.concat(pieces).sort_index();g=s.groupby(s.index.to_period('Q'))
    if k=='ipca':v=g.apply(lambda x:100*((1+x/100).prod()-1)).where(g.count()==3)
    elif k in ('primary_flow','nominal_flow','ngdpq'):v=g.sum().where(g.count()==3)
    else:v=g.apply(lambda x:x.iloc[-1] if x.index[-1].month%3==0 else np.nan)
    d[k]=v.reindex(idx)
d['fx_growth']=100*np.log(d.fx).diff();d['rate_change']=d.rate.diff();d['deficit_change']=d.deficit.diff();d['debt_change']=d.debt.diff();d['net_debt_change']=d.net_debt.diff()
d['interest_bill']=d.nominal-d.deficit;d['interest_change']=d.interest_bill.diff();d['oil_growth']=100*np.log(d.oil).diff();d['us_change']=d.us.diff()
d['primary_q']=400*d.primary_flow/d.ngdp12.shift(1);d['interest_q']=400*(d.nominal_flow-d.primary_flow)/d.ngdp12.shift(1)
d.index.name='quarter';d.to_csv(out/'quarterly.csv')
