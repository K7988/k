import pandas as pd,glob,json
st=pd.read_csv(glob.glob('x20/*.csv')[0],encoding='cp949',dtype=str)
st4=pd.read_csv(glob.glob('x19/*.csv')[0],encoding='cp949',dtype=str)
st4.columns=st.columns
sa=pd.read_csv(glob.glob('s25/*.csv')[0],encoding='cp949',dtype=str)
for d in (st,st4):
    for c in ['stor_co','similr_induty_stor_co','opbiz_stor_co','clsbiz_stor_co','frc_stor_co']: d[c]=d[c].astype(float)
num=[c for c in sa.columns if '금액' in c or '건수' in c]
for c in num: sa[c]=sa[c].astype(float)
G={
'관악 서울대입구·샤로수길':['3120159','3110895','3110897'],
'마포 망원·합정':['3120100','3110554','3120101','3110550'],
'광진 건대입구':['3120053','3110140','3110141'],
'영등포 문래':['3120137','3110759','3110764'],
'성동 성수':['3120052','3110131','3120051'],
'강남역 (비추천)':['3120189'],
'홍대 메인 (비추천)':['3120103','3120102'],
'[대학가] 신촌':['3120094','3110573'],
'[대학가] 대학로·혜화':['3120012','3110027'],
'[대학가] 회기·경희대':['3120065','3120064','3110215'],
'[대학가] 안암·고려대':['3120074','3110312','3110313'],
'[대학가] 이대':['3120096','3110582'],
}
PUB='CS100009'; FOOD=[f'CS10000{i}' for i in range(1,10)]  # 9 food types incl pub, excl coffee
def stores(d,codes,q,ind):
    x=d[(d.trdar_cd.isin(codes))&(d.stdr_yyqu_cd==q)&(d.svc_induty_cd.isin(ind))]
    return x
rows=[]
# seoul pub benchmark sales per store
sp=sa[(sa['서비스_업종_코드']==PUB)]
sp_stores=st[(st.svc_induty_cd==PUB)]
def sales_stats(codes):
    x=sp[sp['상권_코드'].isin(codes)] if codes is not None else sp
    tot=x['당월_매출_금액'].sum()
    r=lambda c: x[c].sum()/tot*100 if tot else float('nan')
    return dict(sales=tot, s20=r('연령대_20_매출_금액'), s30=r('연령대_30_매출_금액'),
        night=(x['시간대_21~24_매출_금액'].sum()+x['시간대_00~06_매출_금액'].sum())/tot*100 if tot else 0,
        eve=x['시간대_17~21_매출_금액'].sum()/tot*100 if tot else 0,
        wkend=x['주말_매출_금액'].sum()/tot*100 if tot else 0,
        female=x['여성_매출_금액'].sum()/tot*100 if tot else 0)
def store_quarter_sum(codes):
    x=sp_stores if codes is None else sp_stores[sp_stores.trdar_cd.isin(codes)]
    # store-quarters for sales per store: sum over the quarters present in sales
    return x.groupby('stdr_yyqu_cd').similr_induty_stor_co.sum()
bench=sales_stats(None); bq=store_quarter_sum(None)
bench_sps=bench['sales']/bq[bq.index.isin(sp['기준_년분기_코드'].unique())].sum()
for g,codes in G.items():
    p25=stores(st,codes,'20254',[PUB]); p24=stores(st4,codes,'20244',[PUB])
    f25=stores(st,codes,'20254',FOOD)
    yr=st[(st.trdar_cd.isin(codes))&(st.svc_induty_cd==PUB)]
    avgst=yr.groupby('stdr_yyqu_cd').stor_co.sum().mean()
    clos=yr.clsbiz_stor_co.sum()/avgst*100 if avgst else 0
    opn=yr.opbiz_stor_co.sum()/avgst*100 if avgst else 0
    ss=sales_stats(codes); q=store_quarter_sum(codes)
    sps=ss['sales']/q[q.index.isin(sp['기준_년분기_코드'].unique())].sum() if q.sum() else 0
    rows.append(dict(group=g,pub=int(p25.stor_co.sum()),pub_sim=int(p25.similr_induty_stor_co.sum()),pub24=int(p24.stor_co.sum()),
        food=int(f25.stor_co.sum()),open=round(opn,1),close=round(clos,1),frc=int(p25.frc_stor_co.sum()),
        idx=round(sps/bench_sps*100), s20=round(ss['s20'],1), s30=round(ss['s30'],1), night=round(ss['night'],1), wkend=round(ss['wkend'],1), female=round(ss['female'],1)))
r=pd.DataFrame(rows); pd.set_option('display.width',250); print(r.to_string())
print('bench',{k:round(v,1) for k,v in bench.items() if k!='sales'})
r.to_json('res.json',orient='records',force_ascii=False)
json.dump({k:round(v,1) for k,v in bench.items() if k!='sales'},open('bench.json','w'))
