import json
# 동네 집수리 · 철물: 출장 수리 + 점포 소매
def run(jobs,retail,labor_avg=55000,mat_avg=25000,mat_margin=.30,retail_margin=.35,fixed=None):
    fx=fixed or dict(임차=150,차량유지=45,공과금=25,통신광고=30,보험=12,기타=25,감가=55)
    rev=jobs*(labor_avg+mat_avg)/1e4+retail
    cost=jobs*mat_avg*(1-mat_margin)/1e4+retail*(1-retail_margin)+sum(fx.values())
    return round(rev),round(rev-cost),fx
res={}
for nm,j,r in [('보수',50,80),('기본',80,130),('낙관',110,180)]:
    rev,op,fx=run(j,r); res[nm]=(j,r,rev,op); print(nm,j,r,rev,op)
for j in range(10,120):
    if run(j,j*1.6)[1]>=0: be=j; break
print('BEP jobs',be)
big=dict(임차=250,차량유지=45,공과금=30,통신광고=30,보험=12,기타=25,감가=60)
rv,ob,_=run(80,130,fixed=big); print('12-15평 250만 점포',ob)
s={}
for lab,kw,a in [('의뢰 −30%',{},(56,91)),('공임 −15%',dict(labor_avg=46750),(80,130)),('소매 0',{},(80,0))]:
    s[lab]=run(*a,**kw)[1]
print(s)
json.dump(dict(res=res,be=be,big=ob,sens=s,fx=run(80,130)[2]),open('pnl_ret.json','w'),ensure_ascii=False)
