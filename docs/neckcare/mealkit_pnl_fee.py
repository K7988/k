D=26
def run(cust,ta,fee=0,kit=11000,kitcost=4180,tap=16000,tac=.45):
    drink,side=9000,2000
    rev_fee=cust*fee*D; rev_kit=cust*kit*D; rev_dr=cust*(drink+side)*D; take=ta*tap*D
    rev=rev_fee+rev_kit+rev_dr+take
    cogs=cust*D*(kitcost+drink*.33+side*.35)+take*tac+rev_fee*.05+rev*.02
    cost=cogs+1140e4+450e4+150e4+150e4+rev*(.04+.025+.02)
    op=rev-cost
    return dict(rev=rev/1e4,fee=rev_fee/1e4,kit=rev_kit/1e4,dr=rev_dr/1e4,take=take/1e4,cogs=cogs/1e4,op=op/1e4,opm=op/rev,cash=(op+150e4)/1e4)
def be(**kw):
    for c in range(30,90):
        if run(c,c/3,**kw)['op']>=0: return c
A=dict(); B=dict(fee=4000,kit=8000)
for nm,kw in [('A',A),('B',B)]:
    for c,t in [(45,15),(60,20),(80,25)]:
        r=run(c,t,**kw); print(nm,c,{k:round(v,1) if k!='opm' else f'{v:.1%}' for k,v in r.items()}, 'payback',round(10500/r['cash'],1) if r['cash']>0 else None)
    print(nm,'BE',be(**kw))
# B with takeaway uplift +5/day
r=run(60,25,**B); print('B ta+5',round(r['op']),f"{r['opm']:.1%}")
# B with customers -5% due to fee
r=run(57,19,**B); print('B cust-5%',round(r['op']),f"{r['opm']:.1%}")
# per person spend
print('A pp',11000+9000+2000,'B pp',4000+8000+9000+2000)
