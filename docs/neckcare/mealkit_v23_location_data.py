import sys,json,re
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
D='/tmp/claude-0/s/469348410141/scratchpad/sdl/'; N='/tmp/claude-0/s/469348410141/scratchpad/nc/'
res=json.load(open(D+'res.json')); bench=json.load(open(D+'bench.json')); sc={d['group']:d['score'] for d in json.load(open(D+'score.json'))}
M='#D6246E'; INK='#1B2A2F'; CH='#3A4648'; G='#7F8A88'; LG='#CDD3D2'; DG='#5E6866'
F='font-family="IBM Plex Sans KR, sans-serif"'
short={'관악 서울대입구·샤로수길':'서울대입구·샤로수길','마포 망원·합정':'망원·합정','광진 건대입구':'건대입구','영등포 문래':'문래','성동 성수':'성수','강남역 (비추천)':'강남역','홍대 메인 (비추천)':'홍대 메인','[대학가] 신촌':'신촌','[대학가] 대학로·혜화':'대학로·혜화','[대학가] 회기·경희대':'회기·경희대','[대학가] 안암·고려대':'안암·고려대','[대학가] 이대':'이대'}
for d in res: d['n']=short[d['group']]; d['score']=sc.get(d['group'])
R={d['n']:d for d in res}
TOP={'안암·고려대':1,'건대입구':2,'서울대입구·샤로수길':3}
def hb(rows,mx,unit='',hl=(),lw=120,w=340,ref=None,fmt=None):
    h=len(rows)*22+6+(14 if ref else 0); span=w-lw-52
    o=f'<svg viewBox="0 0 {w} {h}" width="100%" {F}>'
    for k,(l,v) in enumerate(rows):
        y=k*22; bw=v/mx*span; c=M if l in hl else G
        o+=f'<text x="{lw-6}" y="{y+14}" font-size="10.5" text-anchor="end" fill="{INK}">{l}</text><rect x="{lw}" y="{y+4}" width="{max(bw,1):.1f}" height="13" fill="{c}"/><text x="{lw+bw+4:.1f}" y="{y+14}" font-size="10.5" font-weight="700" fill="{M if l in hl else INK}">{fmt(v) if fmt else f"{v}{unit}"}</text>'
    if ref:
        x=lw+ref[0]/mx*span; o+=f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{len(rows)*22+4}" stroke="{INK}" stroke-dasharray="3 3"/><text x="{x:.1f}" y="{h-2}" font-size="9.5" text-anchor="middle" fill="{DG}">{ref[1]}</text>'
    return o+'</svg>'
cand=[d for d in res if d['score'] is not None]; cand.sort(key=lambda d:-d['score'])
score_chart=hb([(d['n'],int(d['score'])) for d in cand],100,'점',hl=set(TOP),lw=128,w=620)
# bubble
W,H,L,T,Rm,B=620,330,50,16,20,40; pw,ph=W-L-Rm,H-T-B
X=lambda v:L+(v-15)/(60-15)*pw; Y=lambda v:T+(v-5)/(32-5)*ph
o=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}><rect x="{X(40):.0f}" y="{T}" width="{X(60)-X(40):.0f}" height="{Y(18)-T:.0f}" fill="{M}" fill-opacity=".06"/><text x="{X(59):.0f}" y="{T+14}" font-size="10.5" text-anchor="end" fill="{M}">타깃 적합 · 낮은 폐업 영역</text>'
for v in (20,30,40,50,60): o+=f'<line x1="{X(v):.0f}" y1="{T}" x2="{X(v):.0f}" y2="{T+ph}" stroke="#EEE"/><text x="{X(v):.0f}" y="{H-24}" font-size="10" text-anchor="middle" fill="{DG}">{v}%</text>'
for v in (10,20,30): o+=f'<line x1="{L}" y1="{Y(v):.0f}" x2="{L+pw}" y2="{Y(v):.0f}" stroke="#EEE"/><text x="{L-6}" y="{Y(v)+4:.0f}" font-size="10" text-anchor="end" fill="{DG}">{v}%</text>'
o+=f'<line x1="{X(bench["s20"]):.0f}" y1="{T}" x2="{X(bench["s20"]):.0f}" y2="{T+ph}" stroke="{INK}" stroke-dasharray="3 3"/><text x="{X(bench["s20"])+4:.0f}" y="{T+ph-4}" font-size="9.5" fill="{DG}">서울 주점 평균 {bench["s20"]}%</text>'
o+=f'<text x="{L+pw/2:.0f}" y="{H-6}" font-size="10.5" text-anchor="middle" fill="{INK}">주점 매출 중 20대 비중 →</text><text x="12" y="{T+ph/2:.0f}" font-size="10.5" text-anchor="middle" fill="{INK}" transform="rotate(-90 12 {T+ph/2:.0f})">연간 폐업률 (위일수록 낮음)</text>'
lab_off={'건대입구':(18,8),'신촌':(20,-12),'홍대 메인':(-10,-12,'end'),'회기·경희대':(-12,-10,'end'),'안암·고려대':(12,4),'서울대입구·샤로수길':(16,-8),'대학로·혜화':(10,-10),'강남역':(-12,20,'end'),'성수':(10,4),'망원·합정':(10,12),'문래':(10,4),'이대':(10,4)}
for d in sorted(res,key=lambda d:-d['pub']):
    x,y=X(d['s20']),Y(d['close']); r=4+d['pub']**0.5*1.1; top=d['n'] in TOP; bad='비추천' in d['group']
    c=M if top else (LG if bad else G)
    o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" fill-opacity="{.85 if top else .55}" stroke="#fff"/>'
for d in res:
    x,y=X(d['s20']),Y(d['close']); off=lab_off.get(d['n'],(10,4)); anc=off[2] if len(off)>2 else 'start'; top=d['n'] in TOP
    o+=f'<text x="{x+off[0]:.1f}" y="{y+off[1]:.1f}" font-size="{11 if top else 10}" font-weight="{700 if top else 400}" text-anchor="{anc}" fill="{M if top else CH}">{(str(TOP[d["n"]])+" ") if top else ""}{d["n"]}{" ✕" if "비추천" in d["group"] else ""}</text>'
bubble=o+'</svg>'
T2='<table><tr><th>상권</th><th>주점 수<br><span style="font-weight:400">25.4Q (전년)</span></th><th>외식업<br>점포</th><th>연간<br>폐업률</th><th>20대<br>매출 비중</th><th>21시 이후<br>매출 비중</th><th>점포당<br>매출 지수</th><th>종합<br>점수</th></tr>'
order=[d['n'] for d in cand]+['강남역','홍대 메인','이대']
for n in order:
    d=R[n]; top=n in TOP; e=lambda t:f'<b class="g">{t}</b>' if top else t
    T2+=f'<tr><td>{e(("①②③"[TOP[n]-1]+" ") if top else "")}{e(n) if top else n}{" <span style=color:var(--mute)>(비추천)</span>" if "비추천" in d["group"] else ""}{" <span style=color:var(--mute)>(소규모)</span>" if n=="이대" else ""}</td><td>{d["pub"]} ({d["pub24"]})</td><td>{d["food"]}</td><td>{d["close"]}%</td><td>{e(str(d["s20"])+"%") if top else str(d["s20"])+"%"}</td><td>{d["night"]}%</td><td>{d["idx"]}</td><td>{e(int(d["score"])) if d["score"] is not None else "—"}</td></tr>'
T2+=f'<tr><td style="color:var(--mute)">서울 전체 주점</td><td>—</td><td>—</td><td>—</td><td>{bench["s20"]}%</td><td>{bench["night"]}%</td><td>100</td><td>—</td></tr></table>'
seoul_map=open(N+'map_seoul2.svg').read(); anam_map=open(N+'map_anam.svg').read()
a=s.index('<section id="s8">'); b=s.index('</section>',a); sec=s[a:b]
head=sec[:sec.index('</div>',sec.index('<div class="sh">'))+6]
ti=sec.index('<table>',sec.index('점포 조건')-60); te=sec.index('</table>',ti)+8; cond=sec[ti:te]
an,gd,sa=R['안암·고려대'],R['건대입구'],R['서울대입구·샤로수길']
main=f'''
<div class="sbody"><div class="sc">
  <div class="msg">서울시 상권 데이터로 다시 따져 보니 1순위는 <b class="g">안암 · 고려대</b>, 대안은 <b class="g">건대입구</b>입니다.<br>주점 매출에서 20대 비중이 높고, 주점 폐업률은 낮은 대학가에서 시작합니다.</div>
  <p>이전 판의 추천은 1인 가구 비율과 정성 판단에 기댔습니다. 이번에는 <b>서울시 상권분석서비스(2025년 4개 분기)</b>의 점포 수 · 개업 · 폐업과 카드 기반 추정매출을 상권별로 묶어 다시 계산했습니다. 기준은 세 가지입니다. ① 주점 매출 중 <b>20대 비중</b>(타깃 적합, 가중치 40%) ② 주점 <b>연간 폐업률</b>(낮을수록 좋음, 30%) ③ <b>점포당 매출 지수</b>(서울 주점 평균 = 100, 30%).</p>
  <h4 class="h4">서울 추천 출점 지도 (데이터 반영)</h4><div class="map">{seoul_map}</div>
  <h4 class="h4">상권 종합 점수 (100점)</h4>{score_chart}
  <div class="note">점수는 후보 9곳 안에서 각 지표를 0~100으로 바꾼 뒤 가중 평균한 상대 점수입니다. 비추천 2곳과 주점이 13곳뿐인 이대는 비교에서 뺐습니다.</div>
  <h4 class="h4">20대 매출 비중 × 폐업률 (원 크기 = 주점 수)</h4>{bubble}
  <h4 class="h4">상권별 주점 데이터 (서울시 상권분석서비스 2025)</h4>{T2}
  <div class="note">주점 = 서비스 업종 ‘호프-간이주점’. 외식업 점포 = 한식 · 중식 · 일식 · 양식 · 제과 · 패스트푸드 · 치킨 · 분식 · 주점 9개 업종(커피 제외). 연간 폐업률 = 2025년 분기별 폐업 점포 수 합 ÷ 분기 평균 점포 수(자체 계산). 점포당 매출 지수 = 추정매출 합 ÷ 유사 업종 점포 수, 서울 전체 주점 = 100. 상권은 역 주변 발달상권과 인접 골목상권을 묶었습니다(예: 안암 = 안암역 발달상권 + 안암역 2 · 3번 골목상권).</div>
  <h4 class="h4">순위별 해석</h4>
  <table><tr><th style="width:160px">상권</th><th>데이터가 말하는 것</th><th>역할</th></tr>
  <tr><td><b class="g">① 안암 · 고려대</b></td><td>주점 매출의 <b>{an["s20"]}%</b>가 20대(서울 평균 {bench["s20"]}%의 2배 이상). 연간 폐업률 <b>{an["close"]}%</b>로 후보 중 가장 낮고, 주점 {an["pub"]}곳으로 경쟁이 적당함. 점포당 매출 지수 {an["idx"]}</td><td><b class="g">1호점 1순위</b></td></tr>
  <tr><td><b class="g">② 건대입구</b></td><td>20대 비중 <b>{gd["s20"]}%</b>, 매출 지수 {gd["idx"]}로 수요는 가장 큼. 다만 주점 {gd["pub"]}곳 · 폐업률 {gd["close"]}%로 경쟁이 치열</td><td>1호점 대안 · 2호점</td></tr>
  <tr><td><b class="g">③ 서울대입구 · 샤로수길</b></td><td>폐업률 {sa["close"]}%로 안정적이고 1인 가구가 많지만, 주점 20대 비중 {sa["s20"]}% · 매출 지수 {sa["idx"]}로 술 소비가 상대적으로 약함</td><td>3순위 (기존 1순위에서 하향)</td></tr>
  <tr><td>신촌 · 홍대</td><td>20대 비중은 높지만(신촌 {R["신촌"]["s20"]}%, 홍대 {R["홍대 메인"]["s20"]}%) 신촌은 주점이 1년 새 {R["신촌"]["pub24"]}→{R["신촌"]["pub"]}곳으로 줄었고, 홍대는 폐업률 {R["홍대 메인"]["close"]}%</td><td>보류 · 비추천</td></tr>
  <tr><td>성수 · 망원 · 문래</td><td>매출 지수는 높은 곳도 있으나(성수 {R["성수"]["idx"]}) 20대 비중이 22~24%로 낮고 폐업률이 20~29%</td><td>확장기 검토</td></tr></table>
  <h4 class="h4">1순위 상세: 안암역 · 고려대 일대</h4><div class="map">{anam_map}</div>
  <div class="prow c2"><div class="box"><b>왜 이 구역인가</b><br>고려대 정문과 안암역 사이 생활권은 학생 · 대학원생 · 교직원과 원룸 주거가 겹칩니다. 주점은 많지 않지만 오래 버티는 상권이라, ‘직접 요리하는 술집’이라는 새 형태가 들어갈 자리가 있습니다. 방학(1~2월 · 7~8월) 매출 공백은 주민 · 직장인 대상 포장 키트(C5)로 보완합니다.</div>
  <div class="box"><b>현장 실사 체크리스트</b><br>· 학기 중 · 방학 중 저녁 유동 인구 비교<br>· 반경 300m 주점 수 · 1인 객단가<br>· 배기 덕트 · 전기 용량 · 소방 가능 여부<br>· 1층 임대료 · 보증금 · 권리금 (중개사 3곳 이상)</div></div>
  <h4 class="h4">점포 조건</h4>{cond}
</div><aside class="rail"><div class="rt">근거 데이터</div>
<div class="card"><h3>주점 매출 중 20대 비중</h3>{hb(sorted([(d["n"],d["s20"]) for d in cand],key=lambda t:-t[1]),60,"%",hl=set(TOP),ref=(bench["s20"],"서울 평균 "+str(bench["s20"])+"%"))}<div class="src"><span class="ofc">공식</span> 서울시 상권분석서비스(추정매출-상권) 2025년 · 카드 매출 기반 추정치</div></div>
<div class="card"><h3>주점 연간 폐업률 (낮을수록 좋음)</h3>{hb(sorted([(d["n"],d["close"]) for d in cand],key=lambda t:t[1]),35,"%",hl=set(TOP))}<div class="src"><span class="ofc">공식</span> 서울시 상권분석서비스(점포-상권) 2025년 · 분기 폐업 합 ÷ 평균 점포(자체 계산)</div></div>
<div class="card"><h3>주점 점포당 매출 지수</h3>{hb(sorted([(d["n"],d["idx"]) for d in cand],key=lambda t:-t[1]),160,"",hl=set(TOP),ref=(100,"서울 평균 100"))}<div class="src"><span class="ofc">공식</span> 같은 자료 · 추정매출 ÷ 유사 업종 점포 수, 서울 전체 주점 = 100</div></div>
<div class="card"><h3>데이터 출처와 한계</h3><ul class="rl"><li>서울 열린데이터광장 · 서울시 상권분석서비스(점포-상권, 추정매출-상권) 2025년 파일, 2026년 5월 공개</li><li>소상공인시장진흥공단 상가정보 API는 이 작업 환경에서 연결이 끊겨 사용하지 못함</li><li>추정매출은 카드 결제 기반 추정치로 현금 · 계좌이체 미포함</li><li>상권 범위는 서울시 상권 경계 기준이라 실제 도보권과 다를 수 있음</li></ul><div class="src">임대료는 이 자료에 없어 현장 실사 · 한국부동산원 자료로 보완</div></div>
</aside></div>
'''
s=s[:a]+head+main+s[b:]
s=s.replace('기획서 v2.2 ·','기획서 v2.3 ·')
s=s.replace('<b>출처</b> ·','<b>출처</b> · <a href="https://data.seoul.go.kr/dataList/OA-15577/S/1/datasetView.do">서울시 상권분석서비스(점포-상권)</a> · <a href="https://data.seoul.go.kr/dataList/OA-15572/S/1/datasetView.do">서울시 상권분석서비스(추정매출-상권)</a> ·',1)
open(dst,'w').write(s); print('ok')
