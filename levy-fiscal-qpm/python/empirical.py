"""LP-HAC and recursive SVAR with wild bootstrap. Run from project directory."""
from pathlib import Path
import numpy as np,pandas as pd,statsmodels.api as sm
from statsmodels.tsa.api import VAR
T=Path('output/tables');T.mkdir(parents=True,exist_ok=True)
d=pd.read_csv('data/final/quarterly.csv',index_col=0);d.index=pd.PeriodIndex(d.index,freq='Q')
d=d.loc['2000Q1':'2025Q4'].copy()
for k in (2,3,4):d[f'q{k}']=(d.index.quarter==k).astype(int)
base=['gov','gdp','ipca','fx_growth','rate_change','inv'];out=[]
for shock in ['gov','deficit_change','primary_q']:
 for sample in ['all','pre_covid','covid_controls']:
  for lag in [2,4]:
   controls=list(dict.fromkeys(base+[shock])); X=d[[shock,'oil_growth','us_change','q2','q3','q4']].copy()
   for v in controls:
    for l in range(1,lag+1):X[f'{v}_L{l}']=d[v].shift(l)
   if sample=='covid_controls':
    for q in pd.period_range('2020Q1','2021Q4',freq='Q'):X['d'+str(q)]=(d.index==q).astype(int)
   for y in ['ipca','fx_growth','rate_change','inv','gdp','debt_change','interest_change','net_debt_change']:
    for h in range(9):
     series=100*np.log1p(d[y]/100) if y in ['ipca','inv','gdp'] else d[y]
     dep=sum(series.shift(-j) for j in range(h+1)).rename('y')
     dat=pd.concat([dep,X],axis=1)
     if sample=='pre_covid':dat=dat.loc[:pd.Period('2019Q4')-h]
     dat=dat.dropna();xx=sm.add_constant(dat.drop(columns='y'),has_constant='add')
     if len(dat)<=xx.shape[1]+10:continue
     fit=sm.OLS(dat.y,xx).fit(cov_type='HAC',cov_kwds={'maxlags':max(4,h+1),'use_correction':True},use_t=True)
     lo,hi=fit.conf_int().loc[shock];out.append([shock,sample,lag,y,h,len(dat),fit.params[shock],fit.bse[shock],lo,hi,fit.pvalues[shock]])
pd.DataFrame(out,columns=['shock','sample','lags','outcome','h','n','beta','se','lo95','hi95','p']).to_csv(T/'lp.csv',index=False)
sv=[];diagnostics=[];rng=np.random.default_rng(20261126)
for sample in ['all','pre_covid','covid_controls']:
 for order_name,order in [('fiscal_first',base),('activity_first',['gdp','ipca','gov','fx_growth','rate_change','inv'])]:
  for p in [2,4]:
   v=d[order].copy();v[['gov','gdp','inv','ipca']]=100*np.log1p(v[['gov','gdp','inv','ipca']]/100)
   ex=d[['oil_growth','us_change','q2','q3','q4']].copy()
   if sample=='covid_controls':
    for q in pd.period_range('2020Q1','2021Q4',freq='Q'):ex['d'+str(q)]=(d.index==q).astype(int)
   z=pd.concat([v,ex],axis=1).dropna()
   if sample=='pre_covid':z=z.loc[:'2019Q4']
   fit=VAR(z[order],exog=z[ex.columns]).fit(p);stable=fit.is_stable();diagnostics.append([sample,order_name,p,fit.nobs,stable,fit.aic,fit.bic])
   if not stable:continue
   ir=fit.irf(8);shock=order.index('gov');scale=ir.orth_irfs[0,shock,shock];point=np.cumsum(ir.orth_irfs[:,:,shock]/scale,axis=0)
   res=np.asarray(fit.resid);init=z[order].to_numpy()[:p];coefs=fit.coefs;deterministic=np.asarray(fit.params.iloc[:1+len(ex.columns)]);exarr=z[ex.columns].to_numpy();sims=[]
   for b in range(199):
    vstar=np.zeros_like(z[order].to_numpy());vstar[:p]=init;w=rng.choice([-1.,1.],size=len(res))
    for t in range(p,len(z)):
     vstar[t]=np.r_[1.,exarr[t]]@deterministic+sum(coefs[j]@vstar[t-j-1] for j in range(p))+w[t-p]*res[t-p]
    try:
     bfit=VAR(pd.DataFrame(vstar,columns=order),exog=z[ex.columns].reset_index(drop=True)).fit(p)
     if not bfit.is_stable():continue
     bir=bfit.irf(8).orth_irfs;sims.append(np.cumsum(bir[:,:,shock]/bir[0,shock,shock],axis=0))
    except (ValueError,np.linalg.LinAlgError):continue
   lo,hi=np.quantile(sims,[.025,.975],axis=0) if len(sims)>30 else (np.full_like(point,np.nan),np.full_like(point,np.nan))
   for h in range(9):
    for j,y in enumerate(order):sv.append([sample,order_name,p,y,h,fit.nobs,point[h,j],lo[h,j],hi[h,j],len(sims)])
pd.DataFrame(sv,columns=['sample','ordering','lags','outcome','h','n','beta','lo95','hi95','bootstrap_draws']).to_csv(T/'svar.csv',index=False)
pd.DataFrame(diagnostics,columns=['sample','ordering','lags','n','stable','aic','bic']).to_csv(T/'svar_diagnostics.csv',index=False)
