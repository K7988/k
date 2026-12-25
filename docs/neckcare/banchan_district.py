import csv,glob,io,collections,json
B='/tmp/claude-0/s/469348410141/scratchpad/sdl/'
T='반찬가게'
st=collections.defaultdict(lambda: collections.defaultdict(float))
for r in csv.DictReader(io.StringIO(open(glob.glob(B+'x20/*.csv')[0],'rb').read().decode('cp949'))):
    if r['svc_induty_cd_nm']!=T: continue
    k=(r['trdar_cd'],r['trdar_cd_nm'],r['trdar_se_cd_nm']); q=r['stdr_yyqu_cd'][-1]
    st[k]['s'+q]+=float(r['stor_co'] or 0); st[k]['c']+=float(r['clsbiz_stor_co'] or 0)
sal=collections.defaultdict(lambda: collections.defaultdict(float))
for r in csv.DictReader(io.StringIO(open(glob.glob(B+'s25/*.csv')[0],'rb').read().decode('cp949'))):
    if r['서비스_업종_코드_명']!=T: continue
    k=r['상권_코드']; a=sal[k]
    a['amt']+=float(r['당월_매출_금액']); a['a30']+=float(r['연령대_30_매출_금액'])+float(r['연령대_20_매출_금액']); a['eve']+=float(r['시간대_17~21_매출_금액'])
tot_amt=sum(a['amt'] for a in sal.values()); tot30=sum(a['a30'] for a in sal.values()); toteve=sum(a['eve'] for a in sal.values())
print('서울 반찬 20-30대 비중',round(tot30/tot_amt*100,1),'17-21시',round(toteve/tot_amt*100,1))
rows=[]
for (cd,nm,se),d in st.items():
    avg=sum(d['s'+q] for q in '1234')/4
    if avg<4 or cd not in sal: continue
    a=sal[cd]; per=a['amt']/avg/1e4
    rows.append(dict(nm=nm,se=se,stores=round(avg,1),close=round(d['c']/avg*100,1),per=round(per),y=round(a['a30']/a['amt']*100,1),eve=round(a['eve']/a['amt']*100,1)))
print(len(rows))
import statistics
def norm(v,lo,hi): return max(0,min(1,(v-lo)/(hi-lo)))
P=[r['per'] for r in rows]; Y=[r['y'] for r in rows]; C=[r['close'] for r in rows]; E=[r['eve'] for r in rows]
q=lambda L,p: sorted(L)[int(len(L)*p)]
for r in rows:
    r['score']=round(100*(0.35*norm(r['per'],q(P,.1),q(P,.9))+0.25*norm(r['y'],q(Y,.1),q(Y,.9))+0.25*(1-norm(r['close'],q(C,.1),q(C,.9)))+0.15*norm(r['eve'],q(E,.1),q(E,.9))))
rows.sort(key=lambda r:-r['score'])
for r in rows[:25]: print(r)
json.dump(rows,open('/tmp/claude-0/s/469348410141/scratchpad/bc/dist.json','w'),ensure_ascii=False)
