import csv,glob,io,collections
B='/tmp/claude-0/s/469348410141/scratchpad/sdl/'
def rd(p):
    return csv.DictReader(io.StringIO(open(p,'rb').read().decode('cp949')))
IND=['한식음식점','분식전문점','호프-간이주점','반찬가게','커피-음료','치킨전문점','제과점','중식음식점','일식음식점','양식음식점','패스트푸드점']
st={}
K={'기준_년분기_코드':'stdr_yyqu_cd','서비스_업종_코드_명':'svc_induty_cd_nm','점포_수':'stor_co','개업_점포_수':'opbiz_stor_co','폐업_점포_수':'clsbiz_stor_co','프랜차이즈_점포_수':'frc_stor_co'}
for yr,p in (('2024',glob.glob(B+'x19/*.csv')[0]),('2025',glob.glob(B+'x20/*.csv')[0])):
    d=collections.defaultdict(lambda: collections.defaultdict(float))
    for r in rd(p):
        r={K.get(k,k):v for k,v in r.items()}
        n=r['svc_induty_cd_nm']
        if n not in IND: continue
        q=r['stdr_yyqu_cd'][-1]
        d[n]['s'+q]+=float(r['stor_co'] or 0); d[n]['c']+=float(r['clsbiz_stor_co'] or 0); d[n]['o']+=float(r['opbiz_stor_co'] or 0); d[n]['f'+q]+=float(r['frc_stor_co'] or 0)
    st[yr]=d
sal=collections.defaultdict(lambda: collections.defaultdict(float))
for r in csv.DictReader(io.StringIO(open(glob.glob(B+'s25/*.csv')[0],'rb').read().decode('cp949'))):
    n=r['서비스_업종_코드_명']
    if n not in IND: continue
    a=sal[n]; a['amt']+=float(r['당월_매출_금액']); a['cnt']+=float(r['당월_매출_건수']); a['wk']+=float(r['주중_매출_금액'])
    for k in ('06~11','11~14','14~17','17~21','21~24','00~06'): a[k]+=float(r[f'시간대_{k}_매출_금액'])
    for k in ('20','30','40','50','60_이상'): a['a'+k]+=float(r[f'연령대_{k}_매출_금액'])
print('업종,점포25Q4,점포증감%,연폐업률%,연개업률%,점포당연매출(만),건당(원),주중%,17시후%,4050+%')
out=[]
for n in IND:
    d=st['2025'][n]; d0=st['2024'][n]; avg=sum(d['s'+q] for q in '1234')/4
    s=sal[n]; per=s['amt']/avg/1e4; tk=s['amt']/s['cnt']
    eve=(s['17~21']+s['21~24']+s['00~06'])/s['amt']*100; mid=(s['a40']+s['a50']+s['a60_이상'])/s['amt']*100
    g=(d['s4']/d0['s4']-1)*100
    row=(n,int(d['s4']),round(g,1),round(d['c']/avg*100,1),round(d['o']/avg*100,1),round(per),round(tk),round(s['wk']/s['amt']*100,1),round(eve,1),round(mid,1))
    out.append(row); print(','.join(map(str,row)))
import json; json.dump(out,open('/tmp/claude-0/s/469348410141/scratchpad/bc/ind.json','w'),ensure_ascii=False)
