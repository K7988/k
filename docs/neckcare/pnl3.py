import json
WD,WE=17.5,8.5
def run(wd,we,awd=20000,awe=12000,vwd=.64,vwe=.52,fixed=1390e4):
    r1=WD*wd*awd; r2=WE*we*awe; rev=r1+r2; cm=r1*(1-vwd)+r2*(1-vwe); return rev,cm-fixed
res={}
for nm,a,b in [('보수',65,100),('기본',85,140),('낙관',110,190)]:
    rev,op=run(a,b); res[nm]=(a,b,round(rev/1e4),round(op/1e4),round(op/rev*100,1)); print(nm,res[nm])
for k in [x/100 for x in range(50,130)]:
    rev,op=run(85*k,140*k)
    if op>=0: be=(round(85*k),round(140*k)); print('BEP',be); break
rev,op=run(85,140); pb=round(6000e4/(op+110e4)); print('payback',pb)
sens={}
for lab,kw,ab in [('주말 고객 −30%',{},(85,98)),('객단가 −10%',dict(awd=18000,awe=10800),(85,140)),('과일 폐기 +5%p',dict(vwd=.67,vwe=.5325),(85,140)),('임차료 +50%',dict(fixed=1515e4),(85,140)),('평일 고객 −20%',{},(68,140))]:
    r,o=run(*ab,**kw); sens[lab]=round(o/1e4); print(lab,sens[lab])
json.dump(dict(res=res,be=be,pb=pb,sens=sens,base=round(op/1e4)),open('pnl3.json','w'),ensure_ascii=False)
