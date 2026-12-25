import sys,io,base64,json,re
from PIL import Image
TPL='/home/user/k/reports/밀키트술집_사업기획서_v3.3.html'; DST=sys.argv[1]
t=open(TPL).read()
head=t[:t.index('</head>')+7].replace('<title>밀키트 술집 사업기획서 — C FIVE</title>','<title>저녁찬 — 퇴근길 예약 픽업 반찬가게 사업기획서</title>')
script=t[t.rindex('<script>'):]
M='#D6246E'; INK='#1B2A2F'; G='#7F8A88'; LG='#CDD3D2'; DG='#5E6866'
F='font-family="IBM Plex Sans KR, sans-serif"'
D='/tmp/claude-0/s/469348410141/scratchpad/dlimg/'
def img(fn,r=1.6,w=900):
    im=Image.open(D+fn+'.jpg').convert('RGB'); W,H=im.size
    if W/H>r: nw=int(H*r); im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
    else: nh=int(W/r); im=im.crop((0,(H-nh)//2,W,(H-nh)//2+nh))
    im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'JPEG',quality=70,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def fig(fn,cap,r=1.6): return f'<figure style="margin:0"><img src="{img(fn,r)}" alt="{cap}" style="width:100%;display:block"><figcaption style="font-size:11px;color:{G};margin-top:4px">{cap}</figcaption></figure>'
def hbar(items,mx,lw=120,w=330,unit='',dec=1):
    h=len(items)*26+8; o=f'<svg viewBox="0 0 {w} {h}" width="100%" {F}>'
    for i,it in enumerate(items):
        nm,v=it[0],it[1]; c=it[2] if len(it)>2 else G; y=4+i*26; bw=max(1,(w-lw-56)*abs(v)/mx)
        o+=f'<text x="{lw-6}" y="{y+14}" font-size="11" text-anchor="end" fill="{INK}">{nm}</text><rect x="{lw}" y="{y+3}" width="{bw}" height="16" fill="{c}"/><text x="{lw+bw+5}" y="{y+15}" font-size="11" font-weight="700" fill="{c if c!=LG else DG}">{v:,.{dec}f}{unit}</text>'
    return o+'</svg>'
def card(title,body,src): return f'<div class="card"><h3>{title}</h3>{body}<div class="src">{src}</div></div>'
def kpis(L): return '<div class="kpis">'+''.join(f'<div class="kpi"><div class="v {"g" if g else ""}">{v}</div><div class="l">{l}</div><div class="s">{s}</div></div>' for v,l,s,g in L)+'</div>'
OFC='<span class="ofc">공식</span>'; PRS='<span class="prs">보도</span>'; TAG='<span class="tag">가정</span>'
SEOUL=OFC+' 서울시 상권분석서비스 2025 (점포 · 추정매출), 자체 집계'
def sec(id,no,title,en,body,rail):
    return f'''
<section id="{id}">
  <div class="sh"><span class="no">{no}</span><h2>{title}</h2><span class="en">{en}</span></div>
<div class="sbody"><div class="sc">
{body}
</div><aside class="rail"><div class="rt">근거 데이터</div>
{rail}
</aside></div>
</section>'''
ind=json.load(open('/tmp/claude-0/s/469348410141/scratchpad/bc/ind.json'))
I={r[0]:r for r in ind}
# ---------- 01 아이디어 선정
close=sorted([(r[0],r[3],M if r[0]=='반찬가게' else (INK if r[0]=='호프-간이주점' else G)) for r in ind],key=lambda x:x[1])
per=sorted([(r[0],r[5]/10000,M if r[0]=='반찬가게' else (INK if r[0]=='호프-간이주점' else G)) for r in ind],key=lambda x:-x[1])
cand='''<table style="font-size:12.5px"><tr><th>후보</th><th>수요 반복성</th><th>초기 비용</th><th>인력 · 숙련</th><th>폐업률 (서울)</th><th>실패 시 손실</th><th>종합</th></tr>
<tr><td class="k" style="color:#D6246E">반찬 · 한끼 전문점</td><td>매일 · 주 2~3회</td><td>약 1억 원</td><td>조리 1 + 보조</td><td><b class="g">8.9%</b></td><td>작음</td><td><b class="g">1순위</b></td></tr>
<tr><td class="k">한식 백반 · 국밥</td><td>매일</td><td>1.5억 원+</td><td>조리 · 홀 3~4명</td><td>16.9%</td><td>중간</td><td>2순위</td></tr>
<tr><td class="k">밀키트 술집 (C FIVE)</td><td>주 1회 이하</td><td>1.85억 원</td><td>2명 + 파트</td><td>18.9% (호프)</td><td>큼</td><td>3순위</td></tr>
<tr><td class="k">커피 · 음료</td><td>매일</td><td>1억 원+</td><td>2~3명</td><td>21.7%</td><td>중간</td><td>과밀</td></tr>
<tr><td class="k">치킨 · 패스트푸드</td><td>주 1회</td><td>1억 원+</td><td>2~3명 + 배달</td><td>36.5~43.8%</td><td>중간</td><td>비추천</td></tr></table>'''
s01=sec('s1','01','아이디어 선정 · 왜 반찬가게인가','WHY THIS IDEA',f'''
  <div class="msg">서울시 상권 데이터로 요식업 11개 업종을 비교하면, <b class="g">반찬가게는 폐업률이 가장 낮고(연 8.9%) 점포당 매출이 가장 높은</b> 업종입니다.<br>새로운 업태를 만드는 대신, 검증된 수요에 <b class="g">‘퇴근길 · 젊은 맞벌이’라는 빈자리</b>를 더합니다.</div>
  <p>앞서 만든 밀키트 술집 기획의 성공 확률을 따져 보며 얻은 교훈은 세 가지입니다. ① 새로운 업태보다 <b>이미 매일 사는 것</b>이 안전하다, ② 초기 비용과 고정비가 작아야 실패해도 다시 일어난다, ③ 방학 · 계절 · 유행을 타지 않아야 한다. 이 기준으로 요식업 후보를 다시 골랐습니다.</p>
  <div class="trend"><div><h4 class="h4">업종별 연간 폐업률 (서울, 2025)</h4>{hbar(close,45,unit='%')}</div>
  <div><h4 class="h4">업종별 점포당 연 매출 (억 원, 카드 추정)</h4>{hbar(per,4.5,dec=2)}</div></div>
  <p class="note">폐업률 = 2025년 4개 분기 폐업 점포 합 ÷ 평균 점포 수. 매출은 카드 결제 기반 추정매출이라 현금 · 계좌이체는 빠져 있습니다. 반찬가게 분류에는 전통시장 반찬점도 포함됩니다.</p>
  <h4 class="h4">후보 아이디어 비교</h4>
  {cand}
  <div class="box"><b>결론</b> 반찬 · 한끼 전문점을 1순위로 제안합니다. 다만 ‘평범한 반찬가게’는 경쟁이 많으므로, 데이터가 보여 준 공백(저녁 · 20~30대)을 겨냥한 <b class="g">퇴근길 예약 픽업</b> 컨셉으로 차별화합니다(03장).</div>
''',card('반찬가게 핵심 수치 (서울 2025)',kpis([('8.9%','연 폐업률','요식업 11개 중 최저',True),('4.4억','점포당 연 매출','카드 추정, 최고',False),('+0.2%','점포 수 증감','2024→2025, 유지',False),('82.5%','주중 매출 비중','매일 사는 습관',False)]),SEOUL)+
card('비교: 호프 · 간이주점',kpis([('18.9%','연 폐업률','반찬가게의 2배',False),('−7.4%','점포 수 증감','1년 새 감소',False)]),SEOUL))
# ---------- 02 추진배경
age=[('20대',4.3),('30대',12.8),('40대',23.5),('50대',23.8),('60대+',35.4,INK)]
tm=[('06~11시',22.7),('11~14시',24.1),('14~17시',20.6),('17~21시',10.6,M),('21~24시',5.6)]
s02=sec('s2','02','추진배경','BACKGROUND',f'''
  <div class="msg">혼자 · 둘이 사는 집이 늘고 외식비는 오르는데, 퇴근 후 집밥을 차릴 시간은 없습니다.<br>그런데 지금 반찬가게의 손님은 <b class="g">낮 시간 · 50대 이상</b>에 몰려 있습니다.</div>
  <div class="trend"><div><h4 class="h4">① 1인 가구 36.6% (2025)</h4><p>한 집에 한두 명이 사는 가구가 표준이 되면서, 반찬을 대량으로 만들기보다 조금씩 사 먹는 수요가 커집니다.</p></div>
  <div><h4 class="h4">② 외식 물가 상승</h4><p>외식 물가는 2026년 10월 전년 대비 +2.9%로 전체 물가보다 빠르게 오릅니다. 매일 사 먹기엔 부담이 큽니다.</p></div></div>
  <div class="trend"><div><h4 class="h4">③ 간편식 시장은 성숙기</h4><p>간편식 시장은 2026년 약 7조 5천억 원 규모로 완만히 성장할 전망입니다. 배송형 밀키트는 정체(부록 A, 기존 기획서)지만, 동네에서 바로 사는 반찬은 꾸준합니다.</p></div>
  <div><h4 class="h4">④ 반찬가게의 빈자리</h4><p>서울 반찬가게 매출 중 <b class="g">17~21시는 10.6%</b>뿐이고, <b class="g">20~30대 비중은 17.1%</b>입니다. 같은 시간대 한식음식점은 40.5%입니다. 퇴근길 젊은 맞벌이 · 1인 가구는 아직 반찬가게의 주 고객이 아닙니다.</p></div></div>
  <div class="trend"><div><h4 class="h4">반찬가게 매출 — 연령대별 (%)</h4>{hbar(age,40,lw=60)}</div><div><h4 class="h4">반찬가게 매출 — 시간대별 (%)</h4>{hbar(tm,30,lw=70)}</div></div>
  <p class="note">이 공백은 기회일 수도, ‘젊은 층은 반찬을 잘 안 산다’는 신호일 수도 있습니다. 그래서 08장의 사전 예약 테스트로 돈을 크게 쓰기 전에 확인합니다.</p>
  <div class="trend">{fig('u_1498654896293-37aacf113fd9','여러 가지 반찬을 조금씩 — 1~2인 가구 식탁 (분위기 참고 이미지)')}{fig('v_1583224964978-2257b960c3d3','매일 손이 가는 기본 반찬 (분위기 참고 이미지)')}</div>
''',card('생활 변화 수치',kpis([('36.6%','1인 가구 비율','2025 인구주택총조사',True),('+2.9%','외식 물가','2026.10 전년 대비',False),('7.5조','간편식 시장','2026 전망',False)]),OFC+' 국가데이터처 · '+PRS+' 식품외식 전망 자료')+
card('반찬가게 손님 구조',kpis([('35.4%','60대 이상 매출','가장 큰 손님',False),('17.1%','20~30대 매출','공백',True),('10.6%','17~21시 매출','공백',True),('40.5%','한식음식점 17~21시','비교',False)]),SEOUL))
# ---------- 03 컨셉
flow=f'<svg viewBox="0 0 660 96" width="100%" {F}>'
steps=[('① 주문','오후 3시까지 앱 · 카톡'),('② 조리','당일 아침 · 오후 조리'),('③ 포장','1~2인 소포장 · 이름표'),('④ 픽업','18~21시 퇴근길 1분'),('⑤ 구독','주 2~3회 정기 세트')]
for i,(a,b) in enumerate(steps):
    x=i*132+4; c=M if i==3 else INK
    flow+=f'<rect x="{x}" y="8" width="118" height="70" rx="6" fill="{c}"/><text x="{x+59}" y="38" font-size="15" font-weight="700" text-anchor="middle" fill="#fff">{a}</text><text x="{x+59}" y="60" font-size="10.5" text-anchor="middle" fill="#fff">{b}</text>'
    if i<4: flow+=f'<path d="M{x+120} 43 h8 m-4 -4 l4 4 l-4 4" stroke="{DG}" stroke-width="2" fill="none"/>'
flow+='</svg>'
s03=sec('s3','03','기획의도 · 사업 컨셉','CONCEPT',f'''
  <div class="msg">한 줄 컨셉: <b class="g">“오후 3시에 주문하고, 퇴근길에 1분 만에 찾아가는 저녁 반찬”</b><br>반찬가게의 안정성에, 예약 · 소포장 · 저녁 영업을 더합니다.</div>
  {flow}
  <table><tr><th style="width:140px">구분</th><th>기존 반찬가게</th><th>저녁찬 (제안)</th></tr>
  <tr><td class="k">주 고객</td><td>낮 시간 · 50대 이상</td><td><b class="g">퇴근길 30~40대 맞벌이 · 1인 가구</b></td></tr>
  <tr><td class="k">판매 방식</td><td>진열 판매 (그날 만든 만큼)</td><td>예약 주문 70% + 진열 30% → 폐기 감소</td></tr>
  <tr><td class="k">포장 단위</td><td>4인 가족 기준</td><td>1~2인 소포장, 3종 세트</td></tr>
  <tr><td class="k">영업 시간</td><td>오전 ~ 저녁 이른 시간</td><td>11~21시, 피크 18~20시</td></tr>
  <tr><td class="k">메뉴</td><td>고정 반찬 위주</td><td>요일별 순환 + 국 · 메인 + 반조리(굽기만)</td></tr>
  <tr><td class="k">재구매</td><td>단골 기억</td><td>주 2~3회 정기 세트 구독, 앱 스탬프</td></tr></table>
  <h4 class="h4">메뉴 구성 (가정)</h4>
  <table><tr><th>라인</th><th>예시</th><th>가격 (가정)</th></tr>
  <tr><td class="k">기본 반찬</td><td>나물 · 볶음 · 조림 · 무침 (요일별 12종)</td><td>소 3,500 / 중 5,500원</td></tr>
  <tr><td class="k">국 · 찌개</td><td>된장국 · 미역국 · 김치찌개 (냉장 1인분)</td><td>4,500~6,000원</td></tr>
  <tr><td class="k">메인 반조리</td><td>양념 불고기 · 제육 · 생선구이 (굽기만)</td><td>7,900~9,900원</td></tr>
  <tr><td class="k"><b class="g">저녁 한 끼 세트</b></td><td>반찬 3 + 국 1 (+ 메인 선택)</td><td><b class="g">12,900원 / 메인 포함 18,900원</b></td></tr>
  <tr><td class="k">정기 세트</td><td>주 2회 · 3회, 요일 지정 픽업</td><td>세트가 10% 할인</td></tr></table>
  <div class="trend">{fig('v_1590301157890-4810ed352733','반찬 3 + 국 + 밥 — 저녁 한 끼 세트 이미지 (분위기 참고)')}{fig('u_1551218808-94e220e084d2','당일 손질 · 당일 조리 — 오픈 키친으로 보여 주기 (분위기 참고)')}</div>
''',card('컨셉이 노리는 숫자',kpis([('18~20시','픽업 피크','퇴근 동선',True),('70%','예약 주문 비중 목표','폐기율 낮춤',False),('5% 이하','폐기율 목표','진열 판매 대비',False),('주 2.5회','정기 고객 구매','목표',False)]),TAG+' 기획 목표치'))
# ---------- 04 브랜드
logo=f'''<svg viewBox="0 0 260 120" width="100%" style="max-width:300px" {F}><rect width="260" height="120" fill="#fff"/>
<circle cx="56" cy="60" r="38" fill="{M}"/><path d="M30 66 h52 a26 20 0 0 1 -52 0z" fill="#fff"/><circle cx="68" cy="40" r="7" fill="#fff"/>
<text x="108" y="62" font-size="30" font-weight="900" fill="{INK}" font-family="Noto Sans KR, sans-serif">저녁찬</text><text x="110" y="84" font-size="10.5" letter-spacing="2" fill="{G}">JEONYEOK CHAN</text></svg>'''
s04=sec('s4','04','브랜드 제안','BRAND',f'''
  <div class="msg">가칭 <b class="g">「저녁찬」</b> — ‘저녁 반찬’을 줄인 말로, 퇴근길 저녁 한 끼라는 컨셉을 이름에 담았습니다.</div>
  <div class="trend"><div>{logo}<p class="note">로고 시안: 그릇(밥) 위로 떠오르는 저녁 달. 마젠타 원 하나로 간판 · 포장 스티커 · 앱 아이콘에 같이 씁니다.</p></div>
  <div><table style="font-size:12.5px"><tr><th>후보</th><th>뜻</th><th>점수 (15)</th></tr>
  <tr><td class="k" style="color:{M}">저녁찬</td><td>저녁 + 반찬, 컨셉이 바로 보임</td><td><b class="g">13</b></td></tr>
  <tr><td class="k">찬장</td><td>반찬 + 찬장(그릇장), 친근</td><td>11</td></tr>
  <tr><td class="k">오늘찬</td><td>오늘 만든 반찬, 신선함</td><td>11</td></tr>
  <tr><td class="k">한끼곳간</td><td>한 끼를 채우는 곳간</td><td>10</td></tr></table></div></div>
  <ul class="pts"><li><strong>슬로건</strong>“3시에 주문, 7시엔 저녁.”</li><li><strong>톤</strong>엄마 손맛보다 ‘깔끔 · 당일 · 투명’ — 조리 시간 · 원산지 · 알레르기를 라벨에 크게</li><li><strong>색</strong>마젠타(포인트) · 잉크(글자) · 포그 그레이(바탕) — 기존 보고서 팔레트와 동일</li></ul>
  <p class="note">점수는 정성 평가입니다. 상표 검색(KIPRIS)은 아직 하지 않았고, ‘찬’은 흔한 말이라 로고 결합 출원을 전제로 합니다.</p>
''',card('라벨에 꼭 넣을 것',('<ul class="rl"><li>조리 시각 (오늘 14:30 조리)</li><li>원산지 · 알레르기 · 소비기한</li><li>데우는 법 · 굽는 시간</li><li>주문자 이름 (예약 픽업)</li></ul>'),TAG+' 기획안'))
# ---------- 05 운영
s05=sec('s5','05','운영 원칙 · 인력','OPERATIONS',f'''
  <div class="msg">조리 숙련자 1명에 의존하지 않도록 <b class="g">레시피 표준화 + 예약 생산</b>으로 운영합니다.<br>홀 서비스가 없어 3명(파트 포함)으로 운영합니다.</div>
  <table><tr><th>인력</th><th>역할</th><th>근무</th><th>월 비용 (가정)</th></tr>
  <tr><td class="k">조리 책임 (대표 겸)</td><td>메인 조리 · 레시피 · 발주</td><td>08~17시</td><td>350만 원</td></tr>
  <tr><td class="k">조리 보조</td><td>손질 · 반찬 조리 · 포장</td><td>09~18시</td><td>280만 원</td></tr>
  <tr><td class="k">파트타임</td><td>저녁 픽업 · 판매 · 마감 정리</td><td>16~21시</td><td>220만 원</td></tr>
  <tr><td class="k">합계</td><td colspan="2">4대보험 · 주휴수당 포함</td><td><b class="g">850만 원</b></td></tr></table>
  <ul class="pts">
  <li><strong>하루 흐름</strong>08시 손질 → 11시 진열 반찬 완성 → 15시 예약 마감 → 15~17시 예약분 조리 · 포장 → 18~20시 픽업 피크 → 21시 마감 · 잔여 할인</li>
  <li><strong>폐기 관리</strong>진열분은 예약 주문을 뺀 나머지만 생산, 19시 이후 남은 반찬은 30% 할인(마감 세일) → 폐기율 5% 이하 목표</li>
  <li><strong>표준화</strong>반찬 40종 레시피 카드(계량 · 시간 · 온도), 주간 메뉴 순환표로 조리 보조도 같은 맛</li>
  <li><strong>위생</strong>즉석판매제조 · 가공업 신고, 냉장 쇼케이스 온도 기록, 여름철(6~9월) 생채 · 무침 축소</li></ul>
  {fig('v_1556909114-f6e7ad7d3136','레시피 카드로 맞추는 표준 조리 (분위기 참고 이미지)',2.4)}
''',card('인력 구조 비교',hbar([('밀키트 술집',860,INK),('저녁찬',850,M),('한식 백반 (추정)',1300,G)],1400,lw=90,unit='만',dec=0),TAG+' 각 기획서 가정치')+
card('업종 인허가',('<ul class="rl"><li>즉석판매제조 · 가공업 영업 신고</li><li>보건증 (전원)</li><li>배달 판매 시 표시 기준 확인</li></ul>'),TAG+' 관할 구청 확인 필요'))
# ---------- 06 경쟁
s06=sec('s6','06','경쟁 · 레퍼런스','COMPETITION',f'''
  <div class="msg">경쟁자는 동네 반찬가게만이 아닙니다. <b class="g">마트 · 편의점 · 온라인 새벽배송</b>과 같은 저녁 한 끼를 두고 겨룹니다.</div>
  <table style="font-size:12.5px"><tr><th>경쟁 유형</th><th>강점</th><th>약점</th><th>저녁찬 대응</th></tr>
  <tr><td class="k">동네 반찬가게 · 전통시장</td><td>가격, 오랜 단골</td><td>4인 기준 · 낮 영업 · 젊은 층 접점 약함</td><td>소포장 · 저녁 픽업 · 예약</td></tr>
  <tr><td class="k">반찬 프랜차이즈</td><td>브랜드 · 공급망</td><td>본사 공장 반찬, 당일 조리 약함</td><td>오픈 키친 · 조리 시각 라벨</td></tr>
  <tr><td class="k">마트 · 편의점 반찬</td><td>접근성, 늦은 시간</td><td>공장 생산 · 맛 단조로움</td><td>당일 조리 · 요일별 메뉴</td></tr>
  <tr><td class="k">온라인 반찬 · 새벽배송</td><td>편리, 선택 폭</td><td>최소 주문 · 배송비 · 포장 쓰레기</td><td>1인분부터, 다회용기 할인</td></tr>
  <tr><td class="k">배달 음식</td><td>바로 먹음</td><td>비쌈(배달비), 매일 먹기 부담</td><td>세트 12,900원, 배달비 없음</td></tr></table>
  <h4 class="h4">진입장벽 보완</h4>
  <ul class="pts"><li><strong>레시피 · 데이터</strong>예약 데이터로 요일 · 날씨별 수요를 쌓아 폐기를 줄임 — 따라 해도 같은 원가를 못 냄</li><li><strong>정기 고객</strong>주 2~3회 구독 고객이 매출의 30% 이상이 되면 경쟁점이 생겨도 흔들림이 작음</li><li><strong>동네 신뢰</strong>조리 시각 · 원산지 공개, 단지 커뮤니티(맘카페 · 단톡) 후기</li></ul>
  <p class="note">반찬 프랜차이즈 · 온라인 반찬 업체의 최신 매장 수 · 매출은 이번 조사에서 확인하지 못했습니다. 공정위 가맹사업 정보공개서로 확인이 필요합니다.</p>
''',card('반찬가게 경쟁 강도 (서울)',kpis([('7,342곳','반찬가게 점포 (2025 4Q)','안정',False),('9.7%','연 개업률','폐업률 8.9%와 비슷',False)]),SEOUL)+
card('밀키트 시장 교훈',('<ul class="rl"><li>배송 · 판매형 밀키트는 성장 정체</li><li>동네 매장 경험과 묶인 형태가 오래감</li></ul>'),PRS+' 기존 기획서 부록 A 정리'))
# ---------- 07 입지
seg=[('골목상권 (주거지)',7.4,M),('전통시장',7.2,G),('발달상권 (역세권)',9.0,INK)]
segp=[('발달상권',9.21,INK),('전통시장',4.96,G),('골목상권',3.81,M)]
s07=sec('s7','07','출점 위치','LOCATION',f'''
  <div class="msg">1호점은 <b class="g">맞벌이 대단지 · 1인 가구 밀집 주거지의 퇴근 동선 1층</b>에 냅니다.<br>역세권 발달상권은 매출이 크지만 임대료와 폐업률이 함께 높습니다.</div>
  <div class="trend"><div><h4 class="h4">상권 유형별 반찬가게 연 폐업률 (%)</h4>{hbar(seg,10,lw=120)}</div><div><h4 class="h4">상권 유형별 점포당 연 매출 (억 원)</h4>{hbar(segp,10,lw=90,dec=2)}</div></div>
  <table><tr><th>입지 유형</th><th>장점</th><th>주의</th><th>평가</th></tr>
  <tr><td class="k" style="color:{M}">A. 신축 대단지 앞 상가</td><td>맞벌이 30~40대 밀집, 퇴근 동선 고정, 정기 구독에 유리</td><td>상가 임대료 · 단지 내 경쟁점</td><td><b class="g">1순위</b></td></tr>
  <tr><td class="k">B. 1인 가구 원룸촌 역 출구</td><td>소포장 수요 큼 (예: 관악 1인 가구 약 64%, 보도)</td><td>객단가 낮음, 이사 잦음</td><td>2순위</td></tr>
  <tr><td class="k">C. 역세권 발달상권</td><td>유동 인구 · 매출 큼</td><td>임대료 높음, 폐업률 9.0%</td><td>3순위</td></tr></table>
  <ul class="pts"><li><strong>점포 조건</strong>10~15평 1층, 역 · 버스 정류장에서 집 쪽 방향, 차 잠시 세울 공간, 배기 · 급배수 가능</li><li><strong>현장 확인</strong>18~20시 보행량(평일 3일), 반경 500m 반찬가게 · 마트 반찬 코너 가격, 단지 세대 수 · 입주 연차</li></ul>
  <p class="note">상권별 반찬가게 매출은 점포가 적고 카드 추정치라 상권 하나하나의 값은 편차가 매우 큽니다(같은 유형 안에서도 수십 배 차이). 그래서 특정 상권 순위 대신 유형별 평균과 현장 조사로 정합니다.</p>
''',card('상권 유형별 반찬가게 (서울 2025)',kpis([('7.4%','골목상권 폐업률','주거지',True),('9.0%','발달상권 폐업률','역세권',False),('3.8억','골목상권 점포당 매출','카드 추정',False),('9.2억','발달상권 점포당 매출','카드 추정',False)]),SEOUL)+
card('1인 가구',('<ul class="rl"><li>전국 36.6% (2025)</li><li>관악구 약 64% (서울 최고, 보도)</li></ul>'),OFC+' 인구주택총조사 · '+PRS+' 서울신문'))
# ---------- 08 론칭
s08=sec('s8','08','론칭 방법 — 작게 시험하고 키우기','LAUNCH',f'''
  <div class="msg">점포를 계약하기 전에 <b class="g">공유주방 + 예약 픽업 테스트(4주)</b>로 ‘젊은 맞벌이가 실제로 사는지’를 확인합니다.</div>
  <table><tr><th>단계</th><th>시기</th><th>할 일</th><th>통과 기준 (가정)</th></tr>
  <tr><td class="k">0. 메뉴 개발</td><td>M−3</td><td>반찬 40종 레시피 · 원가표, 세트 3종 확정</td><td>원가율 38% 이하</td></tr>
  <tr><td class="k" style="color:{M}">1. 예약 테스트</td><td>M−2 (4주)</td><td>공유주방에서 조리, 후보 단지 커뮤니티로 주 3회 예약 픽업 판매</td><td>주문 고객 150명, 재주문율 40%</td></tr>
  <tr><td class="k">2. 점포 계약 · 공사</td><td>M−1</td><td>테스트 반응 좋은 단지 앞 10~15평 계약</td><td>임대료 월 250만 원 이하</td></tr>
  <tr><td class="k">3. 오픈</td><td>M</td><td>테스트 고객 우선 초대, 첫 달 정기 세트 20% 할인</td><td>하루 50건 이상</td></tr>
  <tr><td class="k">4. 안정화</td><td>M+1~M+6</td><td>메뉴 순환 · 폐기율 관리, 배달 앱 저녁 시간만</td><td>하루 65건, 폐기 5% 이하</td></tr></table>
  <ul class="pts"><li><strong>테스트 비용</strong>공유주방 월 150~250만 원 + 식재료 · 포장 — 약 500만 원(가정). 반응이 나쁘면 이 금액으로 멈춥니다</li><li><strong>오픈 이벤트</strong>‘첫 주 3시 주문 시 국 1개 무료’, 단지 커뮤니티 · 관리사무소 게시판, 다회용기 보증금제</li></ul>
''',card('테스트가 확인할 3가지',('<ul class="rl"><li>30~40대가 예약 주문을 쓰는가</li><li>2주 안에 다시 주문하는가</li><li>세트 12,900원이 비싸지 않은가</li></ul>'),TAG+' 기획안')+
card('실패 시 손실',kpis([('약 500만','테스트 후 중단','',True),('약 5,000만','6개월 후 철수','11장',False)]),TAG+' 11장 계산'))
# ---------- 09 사업비 · 수익성
D_=26; fixed=850+280+120+60+80+117; var=0.38+0.04+0.04
def op(n,tk=20000): r=n*tk*D_/1e4; return round(r), round(r-r*var-fixed)
scn=[('보수',50),('기본',65),('낙관',85)]
res=[(nm,n)+op(n) for nm,n in scn]
be=fixed/(1-var); ben=be*1e4/D_/20000
capex=[('주방 설비',2500),('인테리어 · 간판',1500),('냉장 쇼케이스',800),('포장 · POS · 앱',300),('개업 · 초도 재료',400)]
cx=hbar([(a,b,M if a=='주방 설비' else G) for a,b in capex],2700,lw=110,unit='만',dec=0)
pl=hbar([(f'{nm} {n}건',o,M if nm=='기본' else (INK if o<0 else G)) for nm,n,r,o in res],900,lw=80,unit='만',dec=0)
s09=sec('s9','09','초기 사업비 · 수익성 추정','INVESTMENT & P&L',f'''
  <div class="msg">총 소요 자금 <b class="g">약 1억 원</b>(보증금 3,000만 포함) — 밀키트 술집(1.85억)의 절반 수준입니다.<br>기본 시나리오(하루 65건)에서 월 영업이익 약 {res[1][3]}만 원, 손익분기는 하루 약 {ben:.0f}건입니다.</div>
  <div class="trend"><div><h4 class="h4">시설 · 개업비 5,500만 원</h4>{cx}</div><div><table style="font-size:12.5px"><tr><th>구분</th><th>금액</th></tr><tr><td class="k">시설 · 개업비</td><td>5,500만 원</td></tr><tr><td class="k">임차 보증금</td><td>3,000만 원 (회수 가능)</td></tr><tr><td class="k">운영 예비비</td><td>1,500만 원</td></tr><tr><td class="k">합계</td><td><b class="g">1억 원</b></td></tr></table></div></div>
  <h4 class="h4">월 손익 가정</h4>
  <table style="font-size:12.5px"><tr><th>항목</th><th>가정</th></tr>
  <tr><td class="k">매출</td><td>하루 판매 건수 × 건당 20,000원 × 26일 (서울 반찬가게 카드 건당 평균 약 24,500원보다 낮게)</td></tr>
  <tr><td class="k">변동비 46%</td><td>식재료 38% · 포장재 4% · 카드 · 배달 수수료 4%</td></tr>
  <tr><td class="k">고정비 월 {fixed:,}만 원</td><td>인건비 850 · 임차 · 관리비 280 · 공과금 120 · 마케팅 60 · 기타 80 · 감가상각 117 (시설 7,000만 원 ÷ 60개월)</td></tr></table>
  <div class="trend"><div><h4 class="h4">시나리오별 월 영업이익 (만 원)</h4>{pl}</div>
  <div><table style="font-size:12.5px"><tr><th>시나리오</th><th>하루</th><th>월 매출</th><th>월 영업이익</th></tr>
  {''.join(f'<tr><td class="k">{nm}</td><td>{n}건</td><td>{r:,}만</td><td style="color:{M if nm=="기본" else INK}"><b>{o:+,}만</b> ({o/r*100:.1f}%)</td></tr>' for nm,n,r,o in res)}
  </table><p class="note">기본 시나리오 월 매출 {res[1][2]:,}만 원(연 약 {res[1][2]*12/1e4:.1f}억)은 서울 반찬가게 점포당 평균(약 4.4억, 카드 추정)보다 낮게 잡은 값입니다.</p></div></div>
''',card('손익분기',kpis([(f'{ben:.0f}건','하루 손익분기','건당 2만 원',True),(f'{be:,.0f}만','월 손익분기 매출','',False)]),TAG+' 수익성 모델')+
card('밀키트 술집과 비교',kpis([('1.0억','총 소요 자금','술집 1.85억',True),('42~44명','술집 손익분기','하루 손님',False)]),TAG+' 각 기획서 가정치'))
# ---------- 10 투자
cash=res[1][3]+117; pay=round(7000/cash)
s10=sec('s10','10','투자 구조 · 회수','INVESTMENT',f'''
  <div class="msg">보증금을 뺀 투자금 7,000만 원은 기본 시나리오에서 <b class="g">약 {pay}개월</b>(월 현금흐름 약 {cash}만 원)이면 회수됩니다.</div>
  <ul class="pts"><li><strong>구조</strong>대표 직접 운영 + 소수 출자자(예: 2명 × 3,000만 원). 원금 회수 전에는 이익의 70%를 출자자에게, 회수 후 50:50 (가정)</li>
  <li><strong>원칙</strong>확정 수익 · 원금 보장을 약속하지 않음(유사수신 주의), 분기별 손익 공개, 추가 출자 의무 없음</li>
  <li><strong>대표 급여</strong>조리 책임 350만 원을 인건비에 포함 — 대표가 월급을 받으면서도 이익이 남는 구조인지가 핵심 확인 사항</li></ul>
  <table><tr><th>시나리오</th><th>월 현금흐름 (영업이익 + 감가)</th><th>투자금 7,000만 원 회수</th></tr>
  {''.join(f'<tr><td class="k">{nm}</td><td>{o+117:+,}만 원</td><td>{("약 "+str(round(7000/(o+117)))+"개월") if o+117>=150 else "사실상 회수 어려움"}</td></tr>' for nm,n,r,o in res)}</table>
  <p class="note">오픈 초기 2~3개월 적응 기간의 적자는 예비비 1,500만 원으로 대응합니다. 계약 구조는 변호사 · 세무사 검토가 필요합니다.</p>
''',card('회수 기간 비교',kpis([(f'약 {pay}개월','저녁찬 (보증금 제외)','기본',True),('약 25개월','밀키트 술집 원금','기본',False)]),TAG+' 각 기획서 가정치'))
# ---------- 11 리스크
s11=sec('s11','11','리스크 시나리오 · 실패 비용','RISK PLAYBOOK',f'''
  <div class="msg">가장 큰 리스크는 <b class="g">식품 안전 사고</b>와 <b class="g">젊은 층 수요 부족</b>입니다. 미리 정한 기준에 걸리면 정해 둔 순서대로 움직입니다.</div>
  <table style="font-size:12.5px"><tr><th>리스크</th><th>조기 경보</th><th>1차 대응</th><th>최악 시 대응</th></tr>
  <tr><td class="k" style="color:{M}">식중독 · 위생 사고</td><td>여름철 · 이물 · 복통 문의 1건</td><td>온도 기록, 여름 생채 축소, 당일 판매 원칙</td><td>영업배상책임보험, 원인 공개 · 재발 방지</td></tr>
  <tr><td class="k" style="color:{M}">젊은 층 수요 부족</td><td>예약 비중 30% 미만 3개월</td><td>낮 시간 · 50대 이상 진열 판매 강화 (기존 반찬가게 모델)</td><td>메뉴 · 가격을 일반 반찬가게 수준으로 전환</td></tr>
  <tr><td class="k">채소 · 식재료 가격 급등</td><td>원가율 42% 초과</td><td>요일 메뉴 교체, 대체 재료</td><td>세트 가격 500~1,000원 인상 (사전 고지)</td></tr>
  <tr><td class="k">폐기 증가</td><td>폐기율 8% 초과</td><td>예약 마감 시간 조정, 19시 마감 할인</td><td>진열 메뉴 수 축소</td></tr>
  <tr><td class="k">조리 책임자 공백</td><td>대표 질병 · 이탈</td><td>레시피 카드 · 보조 교육</td><td>메뉴 축소 운영, 예약만 받기</td></tr>
  <tr><td class="k">근처 경쟁점 오픈</td><td>반경 300m 신규 반찬점</td><td>정기 고객 혜택 강화</td><td>가격 대신 메뉴 순환 · 당일 조리로 차별</td></tr></table>
  <h4 class="h4">멈추는 시점별 손실</h4>
  {hbar([('예약 테스트 후 중단',500,G),('6개월 후 철수',5000,INK),('밀키트 술집 6개월 철수 (비교)',10100,LG)],11000,lw=170,unit='만',dec=0,w=520).replace('width="100%"','width="100%" style="max-width:560px"')}
  <p class="note">6개월 철수 손실 = 시설 · 개업비 5,500만 원 중 중고 설비로 약 1,600만 원 회수(30%) + 원상복구 약 500만 원 + 초기 적자 약 600만 원. 모두 가정치입니다.</p>
  <ul class="pts"><li><strong>손실 상한</strong>예비비 1,500만 원 중 1,000만 원을 쓰면 전환 회의, 하루 40건 미만 3개월 연속이면 양도 · 철수</li><li><strong>주간 지표</strong>하루 판매 건수 · 예약 비중 · 폐기율 · 원가율 · 재주문율</li></ul>
''',card('리스크가 작은 이유',('<ul class="rl"><li>야간 · 주류 리스크 없음</li><li>방학 · 계절 영향 작음</li><li>투자금이 작아 철수 손실도 작음</li><li>젊은 층이 안 와도 기존 반찬가게 모델로 후퇴 가능</li></ul>'),TAG+' 기획 판단'))
# ---------- 12 확장 · 성공률
s12=sec('s12','12','확장 로드맵 · 성공 가능성','ROADMAP',f'''
  <div class="msg">1호점에서 <b class="g">예약 · 정기 고객 모델</b>을 증명한 뒤, 중앙 조리 + 소형 픽업점으로 확장합니다.</div>
  <table><tr><th>단계</th><th>시기</th><th>내용</th></tr>
  <tr><td class="k">1호점 검증</td><td>0~12개월</td><td>하루 65건, 정기 고객 비중 30%, 폐기 5% 이하</td></tr>
  <tr><td class="k">2 · 3호점</td><td>12~24개월</td><td>1호점 주방을 중앙 조리로 쓰고, 5~8평 픽업 전용점 2곳 (투자 약 4,000만 원씩, 가정)</td></tr>
  <tr><td class="k">구독 · B2B</td><td>24개월~</td><td>단지 정기 배송, 직장 · 어린이집 반찬 납품</td></tr>
  <tr><td class="k">가맹 검토</td><td>36개월~</td><td>직영 1년 이상 운영 요건 충족 후 (가맹사업법)</td></tr></table>
  <h4 class="h4">성공 가능성 비교 (정성 추정)</h4>
  <table><tr><th>기준</th><th>밀키트 술집 (C FIVE)</th><th>저녁찬</th></tr>
  <tr><td class="k">1호점 3년 영업 유지</td><td>약 40~50%</td><td><b class="g">약 60~70%</b></td></tr>
  <tr><td class="k">투자금 5년 내 회수</td><td>약 30~35%</td><td><b class="g">약 50~55%</b></td></tr>
  <tr><td class="k">3개 점포 이상 확장</td><td>약 10% 이하</td><td>약 20%</td></tr>
  <tr><td class="k">크게 성공할 가능성</td><td>높음 (새 업태 · 화제성)</td><td>낮음 (검증된 업종 · 안정형)</td></tr></table>
  <div class="box"><b>판단</b> 저녁찬은 ‘대박’보다 <b class="g">망하지 않을 확률</b>이 높은 아이디어입니다. 근거는 서울 반찬가게의 낮은 폐업률(8.9%), 절반 수준의 투자금, 실패 시 일반 반찬가게로 후퇴할 수 있는 구조입니다. 확률은 업종 통계와 기획 구조를 바탕으로 한 정성 추정이며, 예약 테스트 결과로 다시 매겨야 합니다.</div>
''',card('성공률을 바꿀 3가지',('<ul class="rl"><li>예약 테스트 재주문율 (목표 40%)</li><li>후보 상가 실제 임대료</li><li>반찬 40종 실제 원가율</li></ul>'),TAG+' 확인 과제')+
card('업종 생존 참고',('<ul class="rl"><li>반찬가게 연 폐업률 8.9% (서울 2025)</li><li>전체 신생기업 5년 생존율 36.5%</li></ul>'),SEOUL+' · '+PRS+' 기업생멸행정통계 보도'))
# ---------- assemble
TOC=[('PART 1','왜 이 아이디어인가',[('s1','01','아이디어 선정'),('s2','02','추진배경')]),
     ('PART 2','무엇을 하나',[('s3','03','기획의도 · 컨셉'),('s4','04','브랜드'),('s5','05','운영 · 인력')]),
     ('PART 3','왜 될 수 있나',[('s6','06','경쟁 · 레퍼런스')]),
     ('PART 4','어디서 · 어떻게 여나',[('s7','07','출점 위치'),('s8','08','론칭 방법')]),
     ('PART 5','돈은 얼마나',[('s9','09','사업비 · 수익성'),('s10','10','투자 · 회수')]),
     ('PART 6','실패를 줄이고 키우기',[('s11','11','리스크 · 실패 비용'),('s12','12','확장 · 성공 가능성')])]
nav='<nav class="toc">\n  <div class="t">CONTENTS</div>\n'
for pt,pl,L in TOC:
    nav+=f'  <div class="pt"><b>{pt}</b> {pl}</div>\n'+''.join(f'  <a href="#{i}"><b>{n}</b>{t}</a>\n' for i,n,t in L)
nav+='  <div class="sub">항목을 누르면 해당 섹션으로 이동합니다.</div>\n</nav>'
SECS={'s1':s01,'s2':s02,'s3':s03,'s4':s04,'s5':s05,'s6':s06,'s7':s07,'s8':s08,'s9':s09,'s10':s10,'s11':s11,'s12':s12}
main=''
for pt,pl,L in TOC:
    main+=f'<div class="part"><span>{pt}</span>{pl}</div>'+''.join(SECS[i] for i,n,t in L)
hero=f'<div class="hero"><img src="{img("u_1498654896293-37aacf113fd9",3.2,1500)}" alt=""><div class="cap"><b>3시에 주문하고, 퇴근길에 1분 만에 찾아가는 저녁 반찬.</b><span>1~2인 소포장 · 당일 조리 · 예약 픽업 · 정기 세트 (사진은 분위기 참고 이미지)</span></div></div>'
links=[('서울시 상권분석서비스(점포-상권)','https://data.seoul.go.kr/dataList/OA-15577/S/1/datasetView.do'),('서울시 상권분석서비스(추정매출-상권)','https://data.seoul.go.kr/dataList/OA-15572/S/1/datasetView.do'),
('2025 인구주택총조사','https://www.korea.kr/briefing/policyBriefingView.do?newsId=156772432'),('2026년 10월 소비자물가동향','https://www.korea.kr/briefing/policyBriefingView.do?newsId=156787698'),
('식품외식 전망 자료(KREI)','https://www.krei.re.kr/foodInfo/board/atchDown.do?no=113520'),('간편식 시장 7조 육박(뉴시스)','https://www.newsis.com/view/NISX20260415_0003592169'),
('기업생멸행정통계 보도(SBS Biz)','https://biz.sbs.co.kr/amp/article/20000267089'),('관악구 1인 가구 64%(서울신문)','https://m.go.seoul.co.kr/news/publicnews/seoul_local/news_seoul/2026/08/19/20260819021005?cp=go'),('가맹 통계(파이낸셜뉴스)','https://www.fnnews.com/news/202612170853051242')]
foot='<footer>\n  <b>출처</b> · '+' · '.join(f'<a href="{u}">{n}</a>' for n,u in links)+'<br>\n  사진: <a href="https://unsplash.com">Unsplash</a> (분위기 참고 이미지, 실제 매장 아님)<br>\n  서울시 상권분석서비스 수치는 2025년 4개 분기 파일을 자체 집계한 값이며, 매출은 카드 결제 기반 추정치입니다. 목표치 · 메뉴 · 가격 · 수익성 · 사업비 · 투자 구조 · 성공 가능성은 기획 단계의 가정 · 정성 추정입니다. 인허가 · 투자 계약은 관할 구청 · 변호사 · 세무사 확인이 필요합니다.\n</footer>'
header='''<header>
  <div>
    <div class="kick">BUSINESS PLAN · SIDE-DISH TAKEOUT</div>
    <h1>퇴근길 반찬가게 사업기획서<small>가칭 「저녁찬」 — 오후 3시 주문, 퇴근길 픽업, 1~2인 저녁 반찬 · 한끼 세트</small></h1>
  </div>
  <div>
    <div class="lead">밀키트 술집 기획의 성공 가능성을 검토한 뒤, 서울시 상권 데이터에서 폐업률이 가장 낮은 요식업(반찬가게)에 ‘퇴근길 · 젊은 맞벌이’ 공백을 더한 안정형 아이디어입니다.</div>
    <div class="meta"><span class="ofc">공식</span>공공기관 통계 · <span class="prs">보도</span>언론 · 업계 자료 · <span class="tag">가정</span>기획 가정치<br>기획서 v0.1 · 2026. 12. 25 · 목표 · 수익성 수치는 검토용 가정치</div>
  </div>
</header>'''
html=head+'\n<body>\n<div class="wrap">\n'+header+'\n'+hero+'\n<div class="grid">\n'+nav+'\n<main>\n'+main+'\n</main>\n</div>\n'+foot+'\n</div>\n'+script
open(DST,'w').write(html); print('ok',len(html),res,round(ben,1),pay)
