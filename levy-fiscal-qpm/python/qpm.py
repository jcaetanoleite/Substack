"""Compact version of V2 QPM solver; missing parameters are assumed, not IMF estimates."""
import numpy as np
import pandas as pd
from scipy.sparse import lil_matrix,csc_matrix
from scipy.sparse.linalg import spsolve
from pathlib import Path
V=['y','mci','pc','rmc','rp','rp_gap','pi','p','s','z','i','sd','prim','fi','interest','def','debt','dd','prem','eff']
def solve(h2=0.1,n=120,effort=.6,e1=.5,h1=.6,neutral_pass=1.):
    K=len(V); A=lil_matrix((n*K,n*K)); rhs=np.zeros(n*K); row=0
    def eq(t,terms,val=0):
        nonlocal row
        for v,shift,c in terms:
            k=t+shift
            if k<0:continue
            if k>=n:
                if v=='s':A[row,(n-1)*K+V.index('p')]+=c
                continue
            A[row,k*K+V.index(v)]+=c
        rhs[row]=val;row+=1
    gq=(1.025*1.03)**.25-1;b=93.3
    for t in range(n):
        target=-effort*min((t+1)/8,1)*max(0,1-max(0,t-19)/12)
        eq(t,[('y',0,1),('y',-1,-.65),('mci',0,.15),('fi',0,-.30)])
        eq(t,[('mci',0,1),('i',0,-.8),('pi',1,.8),('prem',0,.8*neutral_pass),('z',0,.2)])
        eq(t,[('pc',0,1),('pc',-1,-.6),('pc',1,-.4),('rmc',0,-.2)])
        eq(t,[('rmc',0,1),('y',0,-.8),('z',0,-.2)])
        eq(t,[('rp',0,1),('rp_gap',0,-1)])
        eq(t,[('rp_gap',0,1),('rp_gap',-1,-.7),('z',0,.1)])
        eq(t,[('pi',0,1),('pc',0,-1),('rp',0,4),('rp',-1,-4)])
        eq(t,[('p',0,1),('p',-1,-1),('pi',0,-.25)])
        eq(t,[('z',0,1),('s',0,-1),('p',0,1)])
        eq(t,[('s',0,1),('s',1,-1),('i',0,.25),('prem',0,-.25)])
        eq(t,[('i',0,1),('i',-1,-.75),('prem',0,-.25*neutral_pass),('y',0,-.05)]+[('pi',j,-.25*1.5/4) for j in range(1,5)])
        eq(t,[('def',0,1),('prim',0,-1),('interest',0,-1)])
        eq(t,[('prim',0,1),('sd',0,-1),('y',0,.5)])
        eq(t,[('fi',0,1),('sd',0,-1),('sd',-1,1)])
        eq(t,[('debt',0,1),('debt',-1,-1/(1+gq)),('def',0,-.25),('y',0,b/(100*(1+gq))),('y',-1,-b/(100*(1+gq))),('pi',0,b/(400*(1+gq)))])
        eq(t,[('sd',0,1),('sd',-1,-.5),('dd',0,.05)],.5*target)
        eq(t,[('dd',0,1),('debt',0,-e1),('dd',1,-(1-e1))])
        eq(t,[('prem',0,1),('prem',-1,-h1),('dd',0,-(1-h1)*h2)])
        eq(t,[('eff',0,1),('eff',-1,-.8),('i',0,-.2)])
        eq(t,[('interest',0,1),('eff',0,-b/100),('debt',-1,-.08)])
    A=csc_matrix(A);x=spsolve(A,rhs);assert np.max(np.abs(A@x-rhs))<1e-8
    z=pd.DataFrame(x.reshape(n,K),columns=V);z.index=np.arange(1,n+1)
    z['inflation_yoy']=z.pi.rolling(4,min_periods=1).sum()/4;z['appreciation']=-z.s
    return z
if __name__=='__main__':
    out=Path('output/tables');out.mkdir(parents=True,exist_ok=True)
    rows=[]
    for a in [0,.05,.1,.2]:
        for n in [80,120]:
            z=solve(a,n);target=.6*(-.6/z.loc[8,'sd']);z=solve(a,n,target)
            rows.append(dict(h2=a,horizon=n,input_effort=target,**z.loc[8].to_dict(),tail_max=z[['y','i','debt','z']].tail(5).abs().max().max()))
    pd.DataFrame(rows).to_csv(out/'qpm_matched_effort.csv',index=False)
