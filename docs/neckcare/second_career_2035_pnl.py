import json
FIX=dict(차량유지=50,보험=20,통신앱=30,창고사무=40,홍보=20,기타=30,감가=40)
def run(subs,reno,dev,b2g,fee=3.0,reno_avg=50,dev_avg=15):
    rev=subs*fee+reno*reno_avg+dev*dev_avg+b2g
    var=subs*0.3+reno*reno_avg*.40+dev*dev_avg*.60
    return round(rev),round(rev-var-sum(FIX.values()))
res={}
for nm,a in [('보수',(50,3,5,0)),('기본',(100,6,10,100)),('낙관',(120,10,15,200))]:
    res[nm]=a+run(*a); print(nm,res[nm])
for s in range(10,130):
    if run(s,s*.06,s*.1,0)[1]>=0: be=s; break
print('BE subs (no B2G)',be)
sens={'구독 −30%':run(70,6,10,100)[1],'개조 공사 −50%':run(100,3,10,100)[1],'B2G 0':run(100,6,10,0)[1],'구독료 2만 원':run(100,6,10,100,fee=2.0)[1]}
print(sens)
json.dump(dict(res=res,be=be,sens=sens,fix=FIX),open('pnl35.json','w'),ensure_ascii=False)
