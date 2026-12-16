"""Reproducible fictional replacement observations: indexed session, basket and equity."""
import numpy as np
import json
from pathlib import Path
SEED=170219
SESSIONS=120
BASKETS=100
EQUITIES=500
def facts(day,baskets=BASKETS,equities=EQUITIES):
    b=np.arange(baskets)[:,None]; e=np.arange(equities)[None,:]
    key=(SEED+day*13249+b*4133+e*1597+b*e*37+day*e*3)%104729
    sector=(e%5+np.zeros_like(b))
    target=(b+day//20)%5+np.zeros_like(e)
    halted=key%43==0
    lots=1+key%29
    fee=2+key%41
    drift=(key//47)%118
    return key,sector,target,halted,lots,fee,drift
def audit():
    result=np.zeros(6,dtype='int64')
    daily=[]
    for d in range(SESSIONS):
        key,s,t,h,l,f,r=facts(d)
        feasible=(s==t)&(~h)&(l>=8)&(f<=18)&(r<=42)
        result+=[key.size,h.sum(),(s==t).sum(),l.sum(),f.sum(),feasible.sum()]
        daily.append(int(feasible.sum()))
    assert result[0]==SESSIONS*BASKETS*EQUITIES
    return dict(zip(('observations','halted','same_sector','lot_checksum','fee_checksum','baseline_candidates'),map(int,result)))|{'daily_baseline_min':min(daily),'daily_baseline_max':max(daily)}
def scalar(d,b,e):
    k=(SEED+d*13249+b*4133+e*1597+b*e*37+d*e*3)%104729
    return (e%5,(b+d//20)%5,k%43==0,1+k%29,2+k%41,(k//47)%118)
def sample():
    return [dict(zip(('day','basket','equity','sector','target','halted','lots','fee','drift'),[d,b,e,*scalar(d,b,e)])) for d in range(0,120,10) for b in range(5) for e in range(30)]
if __name__=='__main__':
    x=audit()
    print(json.dumps(x,indent=2))
    Path('audit.json').write_text(json.dumps(x,indent=2)+'\n')
    fields=('day','basket','equity','sector','target','halted','lots','fee','drift')
    packed=[[r[k] for k in fields] for r in sample()]
    Path('sample.js').write_text('const rows='+json.dumps(packed,separators=(',',':'))+'.map(([day,basket,equity,sector,target,halted,lots,fee,drift])=>({day,basket,equity,sector,target,halted,lots,fee,drift}));\n')
