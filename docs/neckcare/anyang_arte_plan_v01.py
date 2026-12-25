import sys,io,base64,json,math,collections
from PIL import Image
exec(open('/tmp/claude-0/s/469348410141/scratchpad/bc/plan.py').read().split("ind=json.load")[0].replace("TPL=","TPL0=").replace("t=open(TPL).read()","t=open(TPL0).read()"))
head=head.replace('저녁찬 — 퇴근길 예약 픽업 반찬가게 사업기획서','공원찬방 — 안양 아르테자이 1층 상가 사업기획서')
W='/tmp/claude-0/s/469348410141/scratchpad/ayw/'; N='/tmp/claude-0/s/469348410141/scratchpad/nc/'
rows=json.load(open(W+'near.json')); cats=json.load(open(W+'cats.json'))
LJ=lambda f: json.load(open(W+f))['list']
srch=LJ('q_LN_05_02_002.json'); fc=LJ('q_LN_05_01_002.json'); stay=LJ('q_LN_05_02_003.json'); ages=LJ('q_LN_05_01_005.json'); res=LJ('q_LN_05_01_004_999.json')
DL=OFC+' 한국관광 데이터랩 · 안양예술공원 관광지별 분석 (이동통신 · 내비게이션, 2025)'
ST=OFC+' 소상공인시장진흥공단 상가(상권)정보 2026.9, 자체 집계'
# ---------------- maps
meta=json.load(open(N+'ay_meta.json'))['wide']
def px(lat,lon):
    n=2**meta['z']; x=(lon+180)/360*n; y=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
    return (x-meta['x0'])*256,(y-meta['y0'])*256
SITE=(37.41596,126.91807); sx,sy=px(*SITE)
# crop window
cw,ch=900,640; cx0,cy0=int(sx-cw*0.52),int(sy-ch*0.5)
im=Image.open(N+'ay_map_wide.jpg').crop((cx0,cy0,cx0+cw,cy0+ch)); b=io.BytesIO(); im.save(b,'JPEG',quality=78); mb='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
mpp=156543.03*math.cos(math.radians(SITE[0]))/2**meta['z']
def P(lat,lon): x,y=px(lat,lon); return x-cx0,y-cy0
def col(r):
    s=r['상권업종소분류명']
    if s in('카페',) or '빵' in s: return M
    if r['상권업종대분류명']=='음식': return INK
    if r['상권업종대분류명']=='소매': return '#3E8E7E'
    return G
o=f'<svg viewBox="0 0 {cw} {ch}" width="100%" {F}><image href="{mb}" width="{cw}" height="{ch}"/><rect width="{cw}" height="{ch}" fill="#fff" opacity=".25"/>'
X,Y=P(*SITE)
for R,lab in((500,'500m'),(300,'300m')):
    rr=R/mpp; o+=f'<circle cx="{X}" cy="{Y}" r="{rr}" fill="none" stroke="{M}" stroke-width="2" stroke-dasharray="7 5"/><text x="{X+rr*0.70+6}" y="{Y+rr*0.70+14}" font-size="13" font-weight="700" fill="{M}">{lab}</text>'
for r in rows:
    if r['dist']>520: continue
    x,y=P(float(r['위도']),float(r['경도']))
    if 0<x<cw and 0<y<ch: o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="{col(r)}" opacity=".85"/>'
for nm,la,lo,c,dx,dy in [('관악역 (1호선)',37.41852,126.90908,INK,10,-10),('예술공원 진입로 → 안양예술공원',37.41852,126.91873,'#3E8E7E',12,-8)]:
    x,y=P(la,lo); o+=f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/><rect x="{x+dx-4}" y="{y+dy-16}" width="{len(nm)*13+10}" height="22" fill="#fff" opacity=".92"/><text x="{x+dx}" y="{y+dy}" font-size="13.5" font-weight="700" fill="{c}">{nm}</text>'
o+=f'<circle cx="{X}" cy="{Y}" r="15" fill="{M}" stroke="#fff" stroke-width="3"/><text x="{X}" y="{Y+5}" font-size="14" font-weight="700" text-anchor="middle" fill="#fff">★</text>'
o+=f'<rect x="{X+18}" y="{Y+8}" width="232" height="44" fill="#fff" opacity=".94"/><text x="{X+26}" y="{Y+27}" font-size="14" font-weight="700" fill="{M}">아르테자이 1층 상가</text><text x="{X+26}" y="{Y+45}" font-size="12" fill="{DG}">경수대로1166번길 (이면도로)</text>'
lg=[(M,'카페 · 베이커리'),(INK,'음식점'),('#3E8E7E','소매'),(G,'기타 (교육 · 미용 · 의료 등)')]
o+=f'<rect x="10" y="{ch-38}" width="520" height="28" fill="#fff" opacity=".94"/>'
xx=22
for c,t in lg: o+=f'<circle cx="{xx}" cy="{ch-24}" r="6" fill="{c}"/><text x="{xx+10}" y="{ch-19}" font-size="12.5" fill="{INK}">{t}</text>'; xx+=len(t)*12+40
o+='</svg>'; MAP=o
# tenant MD board
ten=[('카페 · 베이커리',['메가MGC커피','컴포즈커피','르플로','윤송베이커리카페'],M),('편의점',['GS25','CU'],G),('음식 · 주점',['진아구(백반)','안양예술김밥','구룡(중식)','미태리파스타','명가통닭','부자막창','모모(초밥)','갓포소요','포차천국','밑져야본전(생맥주)'],INK),('미용 · 피부',['아미헤어살롱','아르테헤어','수아에스테틱'],G),('생활 · 기타',['안양자이안경','더앨리스플라워','상상아지트(공방)','멍냥의민족','희온크레(반려)'],G)]
tb='<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8px">'
for nm,L,c in ten:
    tb+=f'<div style="border-top:4px solid {c};background:#F4F5F5;padding:8px 10px"><div style="font-weight:700;font-size:13px;color:{c if c!=G else INK}">{nm} <span style="color:{DG};font-weight:400">{len(L)}</span></div><div style="font-size:11.5px;line-height:1.6;margin-top:4px">'+'<br>'.join(L)+'</div></div>'
tb+='</div>'
def vbar(items,mx,w=520,h=200,unit='',hl=None,fmt='{:,.0f}'):
    n=len(items); bw=(w-40)/n; o=f'<svg viewBox="0 0 {w} {h}" width="100%" {F}>'
    for i,(lab,v) in enumerate(items):
        bh=(h-46)*v/mx; x=30+i*bw; c=M if (hl and lab in hl) else G
        o+=f'<rect x="{x+bw*0.15}" y="{h-26-bh}" width="{bw*0.7}" height="{bh}" fill="{c}"/><text x="{x+bw/2}" y="{h-30-bh}" font-size="10.5" text-anchor="middle" font-weight="700" fill="{c if c==M else DG}">{fmt.format(v)}{unit}</text><text x="{x+bw/2}" y="{h-10}" font-size="11" text-anchor="middle" fill="{INK}">{lab}</text>'
    return o+'</svg>'
# ---- data derived
sm=[(r['BASE_YM'][4:].lstrip('0')+'월',r['SRCH_CNT']) for r in srch]; stot=sum(v for _,v in sm)
import datetime
wk=collections.defaultdict(list)
for r in fc:
    d=datetime.date(int(r['BASE_YM'][:4]),int(r['BASE_YM'][4:6]),int(r['BASE_YM'][6:]))
    if d.month==1 and d.day==1 or (d.month==12 and d.day==25): continue
    wk['주말' if d.weekday()>=5 else '평일'].append(r['TOU_NUM'])
wd_i=sum(wk['평일'])/len(wk['평일']); we_i=sum(wk['주말'])/len(wk['주말']); ratio=we_i/wd_i
loc_stay=sum(r['TOU_STAY_TM_VAL'] for r in stay if r['NTV_FRN_DIV_NM']=='local')/12
agesum=[(r['CD_NM'].replace('세 이상','+').replace('~','-').replace('세',''),r['TOU_NUM_RAT1']+r['TOU_NUM_RAT2']) for r in ages][::-1]
sido={}; 
for r in res: sido[r['DPTR_REGN_NM']]=r['TOU_NUM']
vtot=sum(sido.values())
top=[]
for s in('경기도','서울특별시'):
    top+= [(r['DPTR_REGN_DTL_NM'].replace('안양시 ','안양 '),r['DTL_TOU_NUM']) for r in res if r['DPTR_REGN_NM']==s and r['DPTR_REGN_DTL_NM']!='_']
top=sorted(top,key=lambda x:-x[1])[:8]
# ================= sections
s01=sec('s1','01','대상지 개요','SITE',f'''
  <div class="msg">대상지는 <b class="g">안양예술공원 진입로 입구 교차로</b>에 붙은 아르테자이(1,021세대) 1층 스트리트형 상가의 이면도로(경수대로1166번길) 점포입니다.<br>주중에는 <b class="g">단지 · 석수동 주민</b>, 주말에는 <b class="g">예술공원 · 관악산 방문객</b>이 지나가는 ‘이중 수요’ 입지입니다.</div>
  <h4 class="h4">대상지 주변 점포 분포 (반경 300 · 500m)</h4>
  {MAP}
  <p class="note">점 하나가 영업 중인 점포 1곳입니다(소상공인시장진흥공단 상가정보 2026년 9월). 지도 © OpenStreetMap contributors.</p>
  <table style="font-size:12.5px"><tr><th style="width:150px">항목</th><th>내용</th></tr>
  <tr><td class="k">단지</td><td>아르테자이 — 지하 3층~지상 28층 12개 동, <b>1,021세대</b>(전용 39~76㎡ 중심), GS건설, 2022~2023년 입주</td></tr>
  <tr><td class="k">상가 구조</td><td>단지 전체 1층 스트리트형 상가. 분양 당시 “연간 약 60만 명이 찾는 예술공원 입구”를 강점으로 홍보</td></tr>
  <tr><td class="k">교통</td><td>관악역(1호선) 도보 약 10분, 경수대로(국도 1호선) 접면, 예술공원 방면 시내버스 5개 노선</td></tr>
  <tr><td class="k">현재 입점</td><td>상가정보 기준 같은 이면도로(경수대로1166번길 9 · 10)에 <b>24개 점포 영업 중</b> — 아래 표</td></tr></table>
  <h4 class="h4">아르테자이 상가 현재 입점 업종 (24곳, 2026.9)</h4>
  {tb}
  <div class="box"><b>읽을 점</b> 같은 건물 안에 카페 · 베이커리가 이미 4곳, 편의점 2곳, 주점 · 고깃집 등 저녁 음식점이 10곳입니다. <b class="g">카페 · 주점을 또 여는 것은 피해야</b> 하고, 단지 주민의 <b class="g">‘매일 장보기 · 끼니’ 업종(반찬 · 과일 · 약국 · 의원 · 세탁)은 비어</b> 있습니다.</div>
''',card('대상지 핵심 수치',kpis([('1,021','아르테자이 세대','12개 동',True),('24','같은 이면도로 영업 점포','2026.9',False),('367','반경 500m 점포','전 업종',False),('1,167','반경 1km 점포','전 업종',False)]),ST+' · '+PRS+' 아주경제 · 메디게이트뉴스(분양 기사)')+
card('반경 500m 업종 구성',hbar([('음식',115,INK),('소매',77),('교육',43),('수리 · 개인',37),('예술 · 스포츠',30),('과학 · 기술',22),('부동산',17)],125,lw=82,dec=0),ST))
s02=sec('s2','02','교통 · 접근성','ACCESS',f'''
  <div class="msg">대상지는 <b class="g">관악역 → 예술공원</b> 보행 동선과 <b class="g">경수대로 차량 동선</b>이 만나는 교차로 코너 뒤편입니다.<br>통과 교통은 많지만 머무는 것은 ‘걸어서 지나가는 사람’입니다. 이면도로 점포는 <b class="g">차량보다 보행 · 단지 출입 동선</b>에 맞춰야 합니다.</div>
  <div class="trend"><div><h4 class="h4">관악역 연간 이용 (2018)</h4>{hbar([('석수역',788.0),('관악역',601.0,M),('명학역',723.1),('안양역',1995.5,INK)],2100,lw=60,unit='만',dec=0)}
  <p class="note">승차 + 하차, 만 명/년. 관악역은 하루 약 1.6만 명이 타고 내리며 안양 시내 전철역 중 가장 적습니다. 출퇴근보다 <b>주말 등산 · 공원 방문</b>의 비중이 큰 역입니다.</p></div>
  <div><h4 class="h4">경수대로 첨두시 교통량 (대/시, 08~09시)</h4>{hbar([('석수역 · 서울 방향 유출',3927,INK),('석수역 · 유입',2946),('석수IC · 광명 유입',3940),('유한양행앞 · 의왕 유입',4692)],5000,lw=150,dec=0)}
  <p class="note">안양 시 경계 유출입 지점 기준. 경수대로는 안양에서 가장 붐비는 간선 중 하나지만, 차량은 교차로를 빠르게 지나가므로 이면도로 점포의 직접 고객은 아닙니다.</p></div></div>
  <table style="font-size:12.5px"><tr><th style="width:140px">동선</th><th>누가</th><th>언제</th><th>점포에 주는 의미</th></tr>
  <tr><td class="k" style="color:{M}">단지 출입</td><td>아르테자이 1,021세대</td><td>매일 07~09시, 18~21시</td><td><b class="g">가장 확실한 고객.</b> 퇴근길 · 장보기 동선</td></tr>
  <tr><td class="k">관악역 → 예술공원</td><td>등산객 · 산책객 · 가족</td><td>주말 10~16시</td><td>도시락 · 간식 · 음료 구매, 하산 후 귀갓길 포장</td></tr>
  <tr><td class="k">경수대로 차량</td><td>통과 차량 · 버스</td><td>상시</td><td>간판 노출 효과만. 주차가 어려워 직접 방문은 적음</td></tr>
  <tr><td class="k">석수동 주거지</td><td>주변 아파트 · 빌라 주민</td><td>매일</td><td>단지 밖 고객층 — 배달 · 예약 픽업으로 확장</td></tr></table>
  <p class="note">수원~구로 BRT 정류장이 단지 앞에 계획됐다는 분양 당시 보도가 있으나, 개통 여부와 정류장 위치는 이번 조사에서 확인하지 못했습니다.</p>
''',card('교통 수치',kpis([('1.6만','관악역 하루 승하차','2018, 601만/년',False),('3,927','경수대로 석수역 유출','대/시, 첨두',False),('5','예술공원 경유 버스','노선',False)]),OFC+' 안양시 ITS 지방계획(2020, 2030 안양도시기본계획 인용) · 정류장 정보 사이트')+
card('주의',f'<p style="font-size:12px;line-height:1.6">교통량 · 승하차는 2018~2019년 계획 문서 수치라 아르테자이 입주(2022~) 이후 변화는 반영되지 않았습니다. 계약 전 평일 · 주말 각 2회 보행량 현장 계수가 필요합니다.</p>',TAG+' 현장 확인 항목'))
s03=sec('s3','03','거주 수요','RESIDENTS',f'''
  <div class="msg">주중 매출의 기반은 <b class="g">단지 1,021세대 + 석수동 약 5.8만 명</b>입니다. 1인 세대 비중이 전국보다 낮은 <b class="g">가족형 주거지</b>라 ‘가족 저녁 한 끼’ 수요가 큽니다.</div>
  <div class="trend"><div><h4 class="h4">석수동 · 만안구 인구 특성</h4>{hbar([('석수동 1인 세대',31.9,M),('전국 1인 세대',36.0),('만안구 고령(65+)',22.8,INK),('만안구 유소년',8.8)],40,lw=110,unit='%')}</div>
  <div><h4 class="h4">아르테자이 세대 구성 (추정)</h4><p>전용 39~76㎡ 중소형 위주로, 신혼 · 자녀 1명 가구와 1~2인 가구가 섞인 단지로 봅니다. 입주 3~4년 차로 <b>30~40대 맞벌이</b> 비중이 높을 것으로 추정합니다(가정).</p>
  <p>단지 세대의 하루 장보기 · 끼니 지출 중 일부만 가져와도 점포 하나를 유지할 수 있습니다. 1,021세대 중 <b class="g">10%(약 100세대)가 주 2회</b> 사면 주중 하루 약 40건입니다.</p></div></div>
  <div class="box"><b>수요 판단</b> 가족형 단지 + 고령층이 많은 구시가지가 겹치는 지역입니다. 젊은 1인 가구 대상 트렌디 업종보다 <b class="g">매일 사는 반찬 · 국 · 한 끼</b>가 맞습니다.</div>
''',card('인구 수치',kpis([('5.8만','석수동 인구','2026.6, 3개 행정동',False),('31.9%','석수동 1인 세대','전국 36%보다 낮음',True),('22.8%','만안구 고령 인구','65세 이상',False)]),PRS+' 주민등록 인구통계 기반 민간 집계(k-calc)'))
s04=sec('s4','04','관광 · 방문객 수요','VISITORS',f'''
  <div class="msg">안양예술공원은 <b class="g">만안구 인기 관광지 1위</b>이고, 2025년 외부 방문객은 이동통신 기준 <b class="g">약 98만 명</b>입니다.<br>방문은 <b class="g">주말에 평일의 약 {ratio:.1f}배</b>로 몰리고, 평균 약 {loc_stay/60:.0f}시간 {loc_stay%60:.0f}분 머뭅니다.</div>
  <h4 class="h4">내비게이션 목적지 검색량 — 월별 (2025, 건)</h4>
  {vbar(sm,14000,hl=('7월','8월','10월','11월'))}
  <p class="note">연간 {stot:,}건. 여름 계곡철(7~8월)과 단풍철(10~11월)이 성수기, 2월 · 9월 · 12월이 비수기입니다.</p>
  <div class="trend"><div><h4 class="h4">방문자 연령 (%)</h4>{hbar([(a,v,M if a in('60-69','50-59') else G) for a,v in agesum],25,lw=60)}</div>
  <div><h4 class="h4">어디서 오나 — 상위 시군구 (명/년)</h4>{hbar([(n,v/1e4,M if '동안' in n else G) for n,v in top],18,lw=90,unit='만',dec=1)}</div></div>
  <div class="trend"><div><h4 class="h4">평일 vs 주말 방문 (예측 지수)</h4>{hbar([('평일 평균',wd_i),('주말 평균',we_i,M)],70,lw=70)}<p class="note">데이터랩 방문자 추이 예측(2026.12~2027.1) 평균. 공휴일 제외.</p></div>
  <div><h4 class="h4">방문객이 점포에 주는 의미</h4><ul class="pts"><li><b>50~60대가 43%</b> — 등산 · 산책 후 막걸리 · 전 · 국밥, 귀갓길 반찬 포장</li><li><b>30대 20% · 아이 동반</b> — 피크닉 도시락 · 간식</li><li><b>안양 동안구 · 금천 · 관악 · 군포</b> 등 근거리 재방문객이 많아 ‘다음에 또 사러 오는’ 단골화 가능</li></ul></div></div>
''',card('방문객 핵심 수치',kpis([('98만','2025 외부 방문객','이동통신 추정',True),('1위','만안구 인기 관광지','데이터랩 순위',False),(f'{ratio:.1f}배','주말 / 평일','방문 지수',True),(f'{loc_stay:.0f}분','평균 체류','내국인',False)]),DL)+
card('방문객 거주지',kpis([(f'{sido["경기도"]/vtot*100:.0f}%','경기',f'{sido["경기도"]/1e4:.0f}만 명',False),(f'{sido["서울특별시"]/vtot*100:.0f}%','서울',f'{sido["서울특별시"]/1e4:.0f}만 명',False),(f'{sido["인천광역시"]/vtot*100:.0f}%','인천','',False)]),DL)+
card('참고: 과거 집계',f'<p style="font-size:12px;line-height:1.6">한국문화관광연구원 주요관광지점 통계 기준 2018년 방문객 60만 3,857명(보도). 집계 방식이 달라 이동통신 추정치(98만)와 직접 비교하지 않습니다.</p>',PRS+' 서울신문 2019.4'))
gap=[('카페 · 베이커리',cats['카페'][0]+cats['빵'][0],cats['카페'][1]+cats['빵'][1],4,'과밀','피함'),('주점 · 생맥주',cats['주점'][0],cats['주점'][1],3,'과밀','피함'),('미용실',cats['미용실'][0],cats['미용실'][1],2,'과밀','피함'),('편의점',cats['편의점'][0],cats['편의점'][1],2,'충분','피함'),
('반찬',cats['반찬'][0],cats['반찬'][1],0,'공백','★ 추천'),('과일 · 채소',cats['과일채소'][0],cats['과일채소'][1],0,'공백','추천'),('약국',cats['약국'][0],cats['약국'][1],0,'공백','유치'),('의원',cats['의원(전체)'][0],cats['의원(전체)'][1],0,'부족','유치'),('세탁',cats['세탁'][0],cats['세탁'][1],0,'부족','추천'),('국밥 · 탕',cats['국밥탕'][0],cats['국밥탕'][1],0,'부족','검토'),('아이스크림 · 디저트',cats['아이스크림'][0],cats['아이스크림'][1],0,'공백','검토'),('샌드위치 · 샐러드',cats['샌드위치샐러드'][0],cats['샌드위치샐러드'][1],0,'공백','검토')]
gt='<table style="font-size:12.5px"><tr><th>업종</th><th>300m</th><th>500m</th><th>아르테 상가</th><th>판단</th><th>우리 점포</th></tr>'
for nm,a,b_,c,j,k in gap:
    cc=M if j=='공백' else (INK if j=='과밀' else DG)
    gt+=f'<tr><td class="k">{nm}</td><td>{a}</td><td>{b_}</td><td>{c}</td><td style="color:{cc};font-weight:700">{j}</td><td>{"<b class=g>"+k+"</b>" if "추천" in k else k}</td></tr>'
gt+='</table>'
s05=sec('s5','05','상권 · 경쟁 현황','SUPPLY',f'''
  <div class="msg">반경 500m 안에 점포 367곳이 있고, 그중 음식점이 115곳(31%)입니다. 음식점은 <b class="g">백반 · 한정식 22곳, 카페 20곳</b>이 가장 많아 예술공원 방문객 대상 식사 · 카페는 이미 포화입니다.</div>
  <div class="trend"><div><h4 class="h4">반경 500m 음식점 — 세부 업종 (곳)</h4>{hbar([('백반 · 한정식',22,INK),('카페',20,M),('요리 주점',11),('빵 · 도넛',8,M),('치킨',8),('돼지고기 구이',7),('김밥 · 분식',6),('국 · 탕 · 찌개',3)],25,lw=100,dec=0)}</div>
  <div><h4 class="h4">예술공원 진입로 250m (관광 상권)</h4><p>진입로 일대 60곳 중 카페 7, 백반 · 한정식 6, 편의점 4, 숙박 3곳입니다. 공원 안쪽은 <b>앉아서 먹는 식사 · 카페</b>가 중심입니다.</p><p>따라서 대상지는 공원 안 식당과 정면 경쟁하기보다, <b class="g">공원 가기 전 · 다녀온 뒤 ‘사 가는’ 점포</b>로 역할을 나누는 것이 맞습니다.</p></div></div>
  <h4 class="h4">업종 공백 분석 — 점포 수 (곳)</h4>
  {gt}
  <p class="note">‘공백 · 부족’은 반경 300m 안에 1곳 이하이고 단지 상가에 없는 업종입니다. 점포 수만 본 것이라 실제 수요는 현장 확인이 필요합니다.</p>
''',card('반경 300 · 500m 핵심',kpis([('9','카페 (300m)','같은 건물 3곳',False),('11','주점 (300m)','과밀',False),('1','반찬가게 (300m)','공백',True),('1','약국 (300m)','공백',True)]),ST)+
card('참고: 반찬가게 생존율',kpis([('8.9%','반찬가게 연 폐업률','서울 2025',True),('21.7%','카페 연 폐업률','서울 2025',False)]),SEOUL))
s06=sec('s6','06','상가 MD 구성 제안','TENANT MIX',f'''
  <div class="msg">아르테자이 상가는 지금 <b class="g">‘저녁 음식 · 카페’에 쏠린 MD</b>입니다. 단지 주민이 매일 이용하는 <b class="g">생활 밀착 업종</b>을 채우면 상가 전체 유동이 늘고, 우리 점포도 함께 삽니다.</div>
  <div class="trend"><div><h4 class="h4">현재 MD (24곳)</h4>{hbar([('음식 · 주점',10,INK),('카페 · 베이커리',4,M),('생활 · 기타',5),('미용 · 피부',3),('편의점',2)],12,lw=100,dec=0)}</div>
  <div><h4 class="h4">제안 MD (빈 점포 · 교체 시)</h4>{hbar([('반찬 · 델리 (우리 점포)',1,M),('약국 + 내과 · 소아과',2,INK),('과일 · 채소',1,INK),('무인 세탁 · 수선',1),('키즈 · 학원',1)],2.4,lw=150,dec=0)}</div></div>
  <table style="font-size:12.5px"><tr><th style="width:150px">구역</th><th>현재</th><th>제안</th><th>이유</th></tr>
  <tr><td class="k">교차로 코너 (가시성 최고)</td><td>카페 · 편의점</td><td>유지</td><td>통과 고객 · 공원 방문객 흡수</td></tr>
  <tr><td class="k" style="color:{M}">이면도로 중간 (단지 출입구 쪽)</td><td>음식점 · 주점</td><td><b class="g">반찬 · 델리, 과일, 약국 · 의원</b></td><td>단지 출입 동선에서 매일 들르는 업종을 모아 ‘생활 클러스터’</td></tr>
  <tr><td class="k">이면도로 안쪽</td><td>미용 · 반려 · 공방</td><td>세탁 · 수선, 키즈 · 학원</td><td>목적 방문 업종은 안쪽에서도 유지 가능</td></tr></table>
  <div class="box"><b>우리 점포 위치 기준</b> 단지 주 출입구와 관악역 방향 보행로 사이, <b class="g">1층 전면 3~4m 이상, 전용 12~15평</b>. 쇼케이스가 밖에서 보이고 차량 잠시 정차가 가능한 자리가 최우선입니다.</div>
''',card('MD 원칙',f'<ul class="pts" style="font-size:12px"><li>같은 업종 3곳 이상은 서로 매출을 깎음 (카페 4곳 = 이미 한계)</li><li>매일 가는 업종이 상가 유동을 만든다 (약국 · 반찬 · 과일)</li><li>저녁 업종과 낮 업종을 섞어 하루 내내 사람이 다니게</li></ul>',TAG+' 상가 MD 일반 원칙'))
menu='''<table style="font-size:12.5px"><tr><th style="width:130px">라인</th><th>대표 상품</th><th>가격 (가정)</th><th>주 고객 · 시간</th><th>매출 비중</th></tr>
<tr><td class="k" style="color:#D6246E">① 매일 반찬</td><td>나물 · 볶음 · 조림 소포장, 김치</td><td>3,500~6,000원</td><td>단지 주민 · 평일 16~20시</td><td>40%</td></tr>
<tr><td class="k" style="color:#D6246E">② 저녁 한 끼 세트</td><td>국 + 메인 + 반찬 3 (2인)</td><td>15,900원</td><td>맞벌이 · 평일 17~20시 예약 픽업</td><td>25%</td></tr>
<tr><td class="k">③ 공원 피크닉</td><td>유부초밥 · 주먹밥 · 전 도시락, 식혜</td><td>6,000~12,000원</td><td>방문객 · 주말 09~13시</td><td>20%</td></tr>
<tr><td class="k">④ 하산길 포장</td><td>전 · 수육 · 국 (막걸리 페어링 추천, 주류는 판매 안 함)</td><td>9,000~18,000원</td><td>50~60대 방문객 · 주말 14~18시</td><td>15%</td></tr></table>'''
s07=sec('s7','07','사업 제안 — 공원찬방','CONCEPT',f'''
  <div class="msg">제안: <b class="g">주중엔 단지의 반찬가게, 주말엔 공원의 도시락 가게</b> — 반찬 · 델리 테이크아웃 전문점 「공원찬방」(가칭).<br>같은 주방 · 같은 직원으로 <b class="g">평일(주민)과 주말(방문객) 두 수요</b>를 모두 잡습니다.</div>
  <div class="trend"><div><h4 class="h4">왜 이 업종인가 — 데이터 요약</h4><ul class="pts"><li><b>공백:</b> 반경 300m 반찬가게 1곳, 단지 상가 0곳</li><li><b>주민:</b> 1,021세대 가족형 단지 + 고령층 많은 석수동</li><li><b>방문객:</b> 연 98만 명, 주말 {ratio:.1f}배, 50~60대 43%</li><li><b>과밀 회피:</b> 카페 · 주점 · 백반은 이미 포화</li><li><b>생존율:</b> 반찬가게 폐업률 8.9%로 요식업 최저 (서울 참고)</li></ul></div>
  <div>{fig('u_1498654896293-37aacf113fd9','평일 — 소포장 반찬과 저녁 한 끼 세트 (분위기 참고 이미지)',1.5)}</div></div>
  <h4 class="h4">상품 MD — 4개 라인</h4>
  {menu}
  <div class="trend"><div><h4 class="h4">요일 · 시간 운영</h4><table style="font-size:12px"><tr><th></th><th>평일 (화~금)</th><th>주말 · 공휴일</th></tr><tr><td class="k">영업</td><td>11~20시</td><td>08~19시</td></tr><tr><td class="k">피크</td><td>17~20시 퇴근 픽업</td><td>09~12시 도시락, 15~18시 하산 포장</td></tr><tr><td class="k">휴무</td><td colspan="2">월요일 (예술공원 · 수목원 월요 휴원과 맞춤)</td></tr></table></div>
  <div><h4 class="h4">차별화 포인트</h4><ul class="pts"><li><b>단지 앱 · 카톡 예약</b> — 오후 3시까지 주문, 퇴근길 1분 픽업</li><li><b>주말 사전 예약 도시락</b> — 가족 · 동호회 단체 주문</li><li><b>계절 메뉴</b> — 여름 계곡철 냉국 · 묵, 단풍철 전 · 수육</li><li><b>소포장 · 1인분 표기</b> — 고령 · 1~2인 가구</li></ul></div></div>
  <p class="note">주류는 판매하지 않습니다(테이크아웃 반찬점 업태 유지, 인허가 · 청소년 문제 회피). 브랜드명은 가칭이며 상표 검색 전입니다.</p>
''',card('컨셉 한 줄',f'<p style="font-size:13px;line-height:1.6"><b class="g">“평일엔 우리 집 반찬, 주말엔 공원 도시락”</b></p>',TAG+' 기획 가정')+
card('객단가 (가정)',kpis([('18,000','평일 객단가','원, 반찬 + 세트',False),('14,000','주말 객단가','원, 도시락 · 포장',False)]),TAG+' 기획 가정'))
capex='''<table style="font-size:12.5px"><tr><th>항목</th><th>금액 (만 원)</th><th>비고</th></tr>
<tr><td class="k">인테리어 · 간판</td><td>3,000</td><td>전용 12~15평, 오픈 쇼케이스</td></tr><tr><td class="k">주방 설비</td><td>2,000</td><td>화구 · 냉장 쇼케이스 · 포장기</td></tr><tr><td class="k">개업 · 초도 물품</td><td>800</td><td>용기 · 초도 식재료 · 홍보</td></tr>
<tr><td class="k">임차 보증금</td><td>3,000</td><td>돌려받는 돈 (가정)</td></tr><tr><td class="k">운영 예비비</td><td>1,200</td><td>초기 3개월 적자 대비</td></tr><tr><td class="k" style="color:#D6246E">합계</td><td><b class="g">10,000</b></td><td>권리금 0 가정 (신축 상가)</td></tr></table>'''
pl='''<table style="font-size:12.5px"><tr><th>시나리오</th><th>평일 하루</th><th>주말 하루</th><th>월 매출</th><th>월 영업이익</th></tr>
<tr><td class="k">보수</td><td>38건</td><td>80건</td><td>2,149만</td><td>−138만</td></tr>
<tr><td class="k" style="color:#D6246E">기본</td><td>50건</td><td>110건</td><td>2,884만</td><td><b class="g">+266만 (9.2%)</b></td></tr>
<tr><td class="k">낙관</td><td>65건</td><td>150건</td><td>3,832만</td><td>+788만 (20.6%)</td></tr></table>'''
s08=sec('s8','08','사업비 · 수익성','NUMBERS',f'''
  <div class="msg">총 소요 자금 <b class="g">약 1억 원</b>, 기본 시나리오 월 영업이익 <b class="g">약 266만 원(9.2%)</b>, 손익분기 <b class="g">평일 42건 · 주말 92건</b>입니다.</div>
  <div class="trend"><div><h4 class="h4">초기 사업비</h4>{capex}</div><div><h4 class="h4">시나리오별 손익</h4>{pl}
  <p class="note">월 26일 영업(평일 17.5일, 주말 8.5일). 변동비 45%(식재료 38 · 포장 4 · 수수료 3). 고정비 월 1,320만(인건비 750 = 조리 1 + 판매 1 + 주말 파트, 임차 250, 공과금 100, 마케팅 50, 기타 70, 감가 100).</p></div></div>
  <div class="trend"><div><h4 class="h4">시나리오별 월 영업이익 (만 원)</h4>{hbar([('보수',-138,INK),('기본',266,M),('낙관',788)],800,lw=50,dec=0)}</div>
  <div><h4 class="h4">민감도 — 기본 대비 (만 원)</h4>{hbar([('주말 손님 −30%',50,INK),('객단가 −10%',108),('원가율 +5%p',122),('임차료 +50%',141),('기본',266,M)],300,lw=110,dec=0)}</div></div>
  <div class="box"><b>판단</b> 주말 매출이 이익의 절반 가까이를 만듭니다. 주말 손님이 30% 줄면 이익이 50만 원으로 떨어지므로, <b class="g">평일 단지 정기 고객을 먼저 확보</b>해 주말 의존도를 낮추는 것이 핵심입니다. 투자 회수는 시설비 7,000만 기준 약 19개월(기본)입니다.</div>
''',card('수익 핵심 수치 (가정)',kpis([('1억','총 소요 자금','보증금 포함',False),('266만','월 영업이익','기본, 9.2%',True),('42 / 92','손익분기 건수','평일 / 주말',False),('19개월','투자 회수','시설비 기준',False)]),TAG+' 기획 가정 · 업계 평균 원가 구조 참고'))
risk='''<table style="font-size:12.5px"><tr><th>리스크</th><th>조기 경보</th><th>대응</th><th>최악 시</th></tr>
<tr><td class="k">주말 방문객 감소 (날씨 · 비수기)</td><td>주말 80건 미만 3주</td><td>단체 예약 도시락, 비수기 국 · 탕 메뉴</td><td>주말 단축 영업, 평일 집중</td></tr>
<tr><td class="k">단지 주민 이용 저조</td><td>정기 세트 가입 50세대 미만 (3개월)</td><td>단지 커뮤니티 시식회, 첫 구독 할인</td><td>석수동 배달 확대</td></tr>
<tr><td class="k">기존 반찬점 · 마트 경쟁</td><td>객단가 15,000원 미만</td><td>소포장 · 예약 픽업으로 차별</td><td>가격대 재조정</td></tr>
<tr><td class="k">식중독 · 위생</td><td>여름 7~8월</td><td>당일 조리 · 당일 판매, 냉장 쇼케이스, 영업배상보험</td><td>메뉴 축소 · 일시 휴업</td></tr>
<tr><td class="k">임대료 · 계약 조건</td><td>월 300만 원 초과 견적</td><td>12평 이하 · 안쪽 자리로 조정</td><td>계약 보류</td></tr></table>'''
s09=sec('s9','09','리스크 · 대응','RISK',f'''
  <div class="msg">가장 큰 위험은 <b class="g">주말 방문객 의존</b>과 <b class="g">여름 위생</b>입니다. 계약 전 테스트로 수요를 먼저 확인합니다.</div>
  {risk}
  <h4 class="h4">실행 순서 (Go / Stop)</h4>
  <table style="font-size:12.5px"><tr><th>단계</th><th>할 일</th><th>통과 기준 (가정)</th><th>들어간 돈</th></tr>
  <tr><td class="k">0. 현장 조사 (2주)</td><td>평일 · 주말 보행량 계수, 임대 견적, 기존 반찬점 가격</td><td>주말 진입로 시간당 300명+, 임대 월 250만 이하</td><td>약 50만</td></tr>
  <tr><td class="k">1. 예약 테스트 (4주)</td><td>공유주방에서 만들어 단지 커뮤니티 · 주말 팝업 판매</td><td>단지 예약 주 100건+, 주말 팝업 하루 60건+</td><td>약 500만</td></tr>
  <tr><td class="k">2. 계약 · 오픈 (2~3개월)</td><td>점포 계약, 인테리어, 인허가(즉석판매제조가공업)</td><td>테스트 통과 시에만 계약</td><td>약 1억</td></tr>
  <tr><td class="k">3. 6개월 점검</td><td>평일 · 주말 건수, 정기 고객 수</td><td>평일 42건 · 주말 92건 이상</td><td>—</td></tr></table>
''',card('실패 비용',kpis([('550만','테스트 단계 중단','현장 조사 + 팝업',True),('약 4,500만','6개월 후 철수','시설 미회수 + 적자',False)]),TAG+' 기획 가정'))
s10=sec('s10','10','결론 · 성공 가능성','SUMMARY',f'''
  <div class="msg">아르테자이 이면도로 1층에는 <b class="g">카페 · 주점이 아니라 ‘반찬 · 델리 테이크아웃’</b>을 제안합니다. 단지 주민의 매일 수요와 예술공원 방문객의 주말 수요를 한 점포로 묶는 것이 이 입지의 가장 큰 기회입니다.</div>
  <table style="font-size:12.5px"><tr><th>대안 업종</th><th>장점</th><th>약점</th><th>평가</th></tr>
  <tr><td class="k" style="color:{M}">반찬 · 델리 (공원찬방)</td><td>공백 업종, 평일 + 주말 이중 수요, 낮은 폐업률</td><td>주말 날씨 영향, 위생 관리</td><td><b class="g">1순위</b></td></tr>
  <tr><td class="k">과일 · 채소 가게</td><td>단지 수요, 공백</td><td>마진 낮음, 폐기 위험</td><td>2순위 (상가 유치 권장)</td></tr>
  <tr><td class="k">국밥 · 전 (하산객)</td><td>50~60대 방문객</td><td>공원 진입로 백반 22곳과 경쟁, 홀 인력</td><td>3순위</td></tr>
  <tr><td class="k">카페 · 디저트</td><td>방문객 많음</td><td>300m 9곳, 같은 건물 3곳</td><td>비추천</td></tr>
  <tr><td class="k">주점</td><td>저녁 매출</td><td>300m 11곳, 상가 이미 3곳</td><td>비추천</td></tr></table>
  <div class="box"><b>성공 가능성 (정성 추정)</b> 1호점 3년 유지 <b class="g">약 60~65%</b>. 반찬가게의 낮은 폐업률과 업종 공백이 강점이고, 주말 방문객 의존과 단지 규모(1,021세대)의 한계가 약점입니다. 예약 테스트를 통과하면 70% 안팎으로 높아진다고 봅니다.</div>
  <p class="note">모든 수익 수치와 성공률은 가정 · 정성 추정입니다. 임대료, 실제 공실 위치, 보행량은 현장 확인이 필요합니다.</p>
''',card('한눈에',kpis([('공백','반찬 · 약국 · 과일','300m 내 1곳 이하',True),('98만','연 방문객','2025',False),('1,021','단지 세대','',False),('60~65%','3년 유지 추정','정성',True)]),TAG+' 정성 판단'))
TOC=[('PART 1','입지 이해',[('s1','01','대상지 개요'),('s2','02','교통 · 접근성')]),('PART 2','수요 분석',[('s3','03','거주 수요'),('s4','04','관광 · 방문객')]),('PART 3','공급 · MD',[('s5','05','상권 · 경쟁'),('s6','06','상가 MD 구성')]),('PART 4','사업 제안',[('s7','07','공원찬방 컨셉'),('s8','08','사업비 · 수익성')]),('PART 5','실패 줄이기 · 결론',[('s9','09','리스크 · 대응'),('s10','10','결론')])]
nav='<nav class="toc">\n  <div class="t">CONTENTS</div>\n'
for pt,pl,L in TOC:
    nav+=f'  <div class="pt"><b>{pt}</b> {pl}</div>\n'+''.join(f'  <a href="#{i}"><b>{n}</b>{t}</a>\n' for i,n,t in L)
nav+='  <div class="sub">항목을 누르면 해당 섹션으로 이동합니다.</div>\n</nav>'
secs=dict(s1=s01,s2=s02,s3=s03,s4=s04,s5=s05,s6=s06,s7=s07,s8=s08,s9=s09,s10=s10)
main=''
for pt,pl,L in TOC:
    main+=f'<div class="part"><span>{pt}</span>{pl}</div>'+''.join(secs[i] for i,_,_ in L)
hero=f'<div class="hero"><img src="{img("v_1583224964978-2257b960c3d3",3.2,1500)}" alt=""><div class="cap"><b>평일엔 우리 집 반찬, 주말엔 공원 도시락.</b><span>단지 1,021세대 + 예술공원 연 98만 방문객을 한 점포로 (사진은 분위기 참고 이미지)</span></div></div>'
links=[('소상공인 상가(상권)정보 2026.9','https://www.data.go.kr/data/15083033/fileData.do'),('한국관광 데이터랩','https://datalab.visitkorea.or.kr/'),('안양시 ITS 지방계획(안)','https://gits.gg.go.kr/resources/report/masterplan/anyangplan.pdf'),('아르테자이 분양(아주경제)','https://www.ajunews.com/view/20191022130911637'),('아르테자이 상가(메디게이트뉴스)','https://medigatenews.com/stand/15297'),('안양예술공원 방문객(서울신문)','https://m.go.seoul.co.kr/news/2019/04/16/20190416500013'),('석수동 인구(k-calc)','https://k-calc.com/region/Gyeonggi-do/Anyang-si/Manan-gu/Seoksu-dong'),('서울시 상권분석서비스','https://data.seoul.go.kr/dataList/OA-15577/S/1/datasetView.do'),('OpenStreetMap','https://www.openstreetmap.org/copyright')]
foot='<footer>\n  <b>출처</b> · '+' · '.join(f'<a href="{u}">{n}</a>' for n,u in links)+'<br>\n  사진: <a href="https://unsplash.com">Unsplash</a> (분위기 참고 이미지, 실제 매장 아님) · 지도 © OpenStreetMap contributors<br>\n  점포 수는 소상공인시장진흥공단 상가정보(2026.9)를 대상지 좌표 기준 반경으로 자체 집계한 값입니다. 방문객 수치는 한국관광 데이터랩의 이동통신 · 내비게이션 기반 추정치입니다. 메뉴 · 가격 · 수익성 · 사업비 · 성공 가능성은 기획 단계의 가정 · 정성 추정이며, 임대 조건 · 공실 · 보행량은 현장 확인이 필요합니다.\n</footer>'
header='''<header>
  <div>
    <div class="kick">BUSINESS PLAN · ANYANG ARTE XI 1F RETAIL</div>
    <h1>안양 아르테자이 1층 상가 사업기획서<small>가칭 「공원찬방」 — 평일엔 단지의 반찬가게, 주말엔 예술공원의 도시락 가게</small></h1>
  </div>
  <div>
    <div class="lead">아르테자이 1층 이면도로(경수대로1166번길) 점포를 대상으로 상권 · 교통 · 거주 · 관광객 데이터를 분석해, 과밀 업종을 피하고 비어 있는 생활 밀착 업종을 찾아 제안합니다.</div>
    <div class="meta"><span class="ofc">공식</span>공공기관 통계 · <span class="prs">보도</span>언론 · 민간 자료 · <span class="tag">가정</span>기획 가정치<br>기획서 v0.1 · 2026. 12. 25 · 수익성 수치는 검토용 가정치</div>
  </div>
</header>'''
html=head+'\n<body>\n<div class="wrap">\n'+header+'\n'+hero+'\n<div class="grid">\n'+nav+'\n<main>\n'+main+'\n</main>\n</div>\n'+foot+'\n</div>\n'+script
open(sys.argv[1],'w').write(html); print('ok',len(html))
