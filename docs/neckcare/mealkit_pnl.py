D=26
def run(cust, ta, label):
    kit,drink,side=11000,9000,2000
    store=cust*(kit+drink+side)*D
    take=ta*16000*D
    rev=store+take
    cogs=cust*D*(kit*.38+drink*.33+side*.35)+take*.45
    waste=rev*.02
    labor=1140e4; rent=450e4; mkt=150e4; dep=150e4
    util=rev*.04; card=rev*.025; supp=rev*.02
    cost=cogs+waste+labor+rent+mkt+dep+util+card+supp
    op=rev-cost
    return dict(label=label,cust=cust,ta=ta,store=store,take=take,rev=rev,cogs=cogs+waste,labor=labor,rent=rent,other=mkt+util+card+supp,dep=dep,op=op,opm=op/rev)
S=[run(45,15,'보수'),run(60,20,'기본'),run(80,25,'낙관')]
for s in S: print({k:(round(v/1e4) if isinstance(v,float) and abs(v)>1000 else v) for k,v in s.items()}, f"cogs% {s['cogs']/s['rev']:.1%} labor% {s['labor']/s['rev']:.1%} fl% {(s['cogs']+s['labor'])/s['rev']:.1%}")
# break-even customers/day with ta = cust/3
for c in range(30,80):
    r=run(c,c/3,'x')
    if r['op']>=0: print('BE cust/day',c, round(r['rev']/1e4)); break
inv=10500e4
for s in S:
    cash=s['op']+s['dep']
    print(s['label'],'monthly cash',round(cash/1e4),'payback months', round(inv/cash,1) if cash>0 else None)
# sensitivity on base
b=run(60,20,'b')
def sens(**kw): pass
