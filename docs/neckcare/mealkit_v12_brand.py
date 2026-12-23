import sys
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
M='#D6246E'; INK='#1B2A2F'; CH='#3A4648'; G='#7F8A88'; LG='#CDD3D2'; FOG='#E3E6E6'; WW='#FAF8F5'; AMB='#F2A33A'
KF='font-family="Noto Sans KR, sans-serif"'; PF='font-family="IBM Plex Sans KR, sans-serif"'
def flask(x,y,sc=1,liquid=M,stroke=INK):
    # flask symbol, origin top-left, size ~ 60x80 * sc
    t=f'translate({x},{y}) scale({sc})'
    return f'''<g transform="{t}"><path d="M22 4 H38 M25 4 V28 L6 66 Q3 74 12 74 H48 Q57 74 54 66 L35 28 V4" fill="none" stroke="{stroke}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M14.5 50 H45.5 L51.5 64 Q53.5 70 47 70 H13 Q6.5 70 8.5 64 Z" fill="{liquid}"/>
<line x1="15" y1="57" x2="45" y2="57" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/><line x1="12" y1="63.5" x2="48" y2="63.5" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>
<path d="M28 44 q-4 -6 1 -11 q1 5 4 6 q2 -4 0 -8 q7 5 3 13" fill="{AMB}"/></g>'''
def corners(x,y,w,h,c=M,l=22,sw=5):
    return (f'<path d="M{x} {y+l} V{y} H{x+l} M{x+w-l} {y} H{x+w} V{y+l} M{x+w} {y+h-l} V{y+h} H{x+w-l} M{x+l} {y+h} H{x} V{y+h-l}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="square"/>')
# --- logo concepts
A=f'''<svg viewBox="0 0 280 170" width="100%" {KF}><rect width="280" height="170" fill="#fff"/>{flask(26,38,1.15)}
<text x="104" y="100" font-size="44" font-weight="900" fill="{INK}" letter-spacing="-1">안주랩</text>
<text x="106" y="126" font-size="12.5" font-weight="700" fill="{M}" letter-spacing="5.2">ANJU LAB</text></svg>'''
B=f'''<svg viewBox="0 0 280 170" width="100%" {KF}><rect width="280" height="170" fill="#fff"/>
<rect x="88" y="20" width="104" height="104" rx="18" fill="{M}"/>
<line x1="186" y1="34" x2="160" y2="116" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><line x1="198" y1="38" x2="174" y2="118" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
<text x="104" y="68" font-size="30" font-weight="900" fill="#fff">안주</text><text x="104" y="104" font-size="30" font-weight="900" fill="#fff">랩</text>
<text x="140" y="150" font-size="12" font-weight="700" fill="{INK}" text-anchor="middle" letter-spacing="4">ANJU LAB · KIT &amp; BAR</text></svg>'''
C=f'''<svg viewBox="0 0 280 170" width="100%" {KF}><rect width="280" height="170" fill="{INK}"/>{corners(46,36,188,90,M,24,5)}
<text x="140" y="92" font-size="40" font-weight="900" fill="#fff" text-anchor="middle" letter-spacing="-1">안주랩</text>
<circle cx="214" cy="54" r="5" fill="{M}"/><text x="140" y="152" font-size="11.5" fill="#fff" fill-opacity=".75" text-anchor="middle" letter-spacing="3">PICK · GRILL · SHOOT · TAKE</text></svg>'''
# --- mono / small usage
mono=f'''<svg viewBox="0 0 560 120" width="100%" style="max-width:600px" {KF}>
<rect width="140" height="120" fill="#fff" stroke="{LG}"/>{flask(40,14,1.05)}<text x="70" y="112" font-size="10" text-anchor="middle" fill="{G}" {PF}>심볼 단독</text>
<rect x="140" width="140" height="120" fill="{INK}"/>{flask(180,14,1.05,M,'#fff')}<text x="210" y="112" font-size="10" text-anchor="middle" fill="#fff" fill-opacity=".7" {PF}>어두운 바탕</text>
<rect x="280" width="140" height="120" fill="{M}"/>{flask(320,14,1.05,'#fff','#fff').replace('fill="'+AMB+'"','fill="#fff"')}<text x="350" y="112" font-size="10" text-anchor="middle" fill="#fff" {PF}>브랜드 컬러 바탕</text>
<rect x="420" width="140" height="120" fill="#fff" stroke="{LG}"/>{flask(460,14,1.05,INK,INK).replace('fill="'+AMB+'"','fill="#fff"')}<text x="490" y="112" font-size="10" text-anchor="middle" fill="{G}" {PF}>1도 인쇄 (스티커 · 도장)</text></svg>'''
# --- palette
pal=[(M,'안주랩 마젠타','#D6246E','로고 · 핵심 강조 · 키트 띠','#fff'),(INK,'잉크','#1B2A2F','글자 · 간판 바탕','#fff'),(CH,'그릴 차콜','#3A4648','테이블 · 철판 · 보조','#fff'),(FOG,'포그 그레이','#E3E6E6','배경 · 쇼케이스','#1B2A2F'),(WW,'키트 화이트','#FAF8F5','패키지 바탕','#1B2A2F'),(AMB,'불꽃 앰버','#F2A33A','불 세기 · 조리 시간 아이콘만','#1B2A2F')]
P=f'<svg viewBox="0 0 600 120" width="100%" {PF}>'
for k,(c,n,h,u,tc) in enumerate(pal):
    x=k*100; w=100
    P+=f'<rect x="{x}" y="0" width="{w-4}" height="70" fill="{c}" stroke="{LG if c in (WW,FOG) else c}"/><text x="{x+8}" y="20" font-size="11" font-weight="600" fill="{tc}">{n}</text><text x="{x+8}" y="60" font-size="10" fill="{tc}">{h}</text><text x="{x}" y="88" font-size="9.5" fill="{CH}">{u.split(" · ")[0]}</text><text x="{x}" y="102" font-size="9.5" fill="{G}">{" · ".join(u.split(" · ")[1:])}</text>'
P+='</svg>'
# --- applications
store=f'''<svg viewBox="0 0 420 300" width="100%" {KF}><rect width="420" height="300" fill="#F1F2F2"/>
<rect x="30" y="40" width="360" height="240" fill="#fff" stroke="{LG}"/><rect x="30" y="40" width="360" height="58" fill="{INK}"/>{flask(48,46,0.62,M,'#fff')}
<text x="96" y="80" font-size="27" font-weight="900" fill="#fff">안주랩</text><text x="214" y="78" font-size="10.5" fill="#fff" fill-opacity=".8" letter-spacing="2">밀키트 · 셀프 안주 바</text>
<rect x="50" y="116" width="190" height="150" fill="#DDE3E2"/><g fill="#fff" stroke="{LG}">{''.join(f'<rect x="{62+i*44}" y="{128+j*44}" width="36" height="34"/>' for i in range(4) for j in range(3))}</g>
<g>{''.join(f'<rect x="{66+i*44}" y="{150+j*44}" width="28" height="8" fill="{M}"/>' for i in range(4) for j in range(3))}</g>
<text x="145" y="285" font-size="10" text-anchor="middle" fill="{CH}" font-family="IBM Plex Sans KR">키트 쇼케이스 (밖에서 보이게)</text>
<rect x="262" y="116" width="110" height="150" fill="{CH}"/><rect x="262" y="116" width="110" height="18" fill="{M}"/><text x="317" y="129" font-size="10" fill="#fff" text-anchor="middle" font-weight="700">오늘의 키트 6</text>
<circle cx="350" cy="200" r="3" fill="#fff"/><text x="317" y="285" font-size="10" text-anchor="middle" fill="{CH}" font-family="IBM Plex Sans KR">입구</text></svg>'''
kit=f'''<svg viewBox="0 0 300 300" width="100%" {KF}><rect width="300" height="300" fill="#F1F2F2"/>
<path d="M60 90 L150 60 L240 90 L150 120 Z" fill="#EFECE6" stroke="{LG}"/><path d="M60 90 L150 120 V250 L60 220 Z" fill="{WW}" stroke="{LG}"/><path d="M150 120 L240 90 V220 L150 250 Z" fill="#EDEAE4" stroke="{LG}"/>
<path d="M60 150 L150 180 V200 L60 170 Z" fill="{M}"/><path d="M150 180 L240 150 V170 L150 200 Z" fill="#B81E5D"/>
<g transform="translate(72,112) skewY(18)"><text x="0" y="0" font-size="13" font-weight="900" fill="{INK}">철판 곱창 볶음</text><text x="0" y="16" font-size="9" fill="{CH}" font-family="IBM Plex Sans KR">2인 · 10분 · 3단계</text>
<g transform="translate(0,64)">{''.join(f'<path d="M{i*13} 10 q-3 -5 1 -9 q1 4 3 5 q2 -3 0 -6 q6 4 2 10z" fill="{AMB if i<2 else LG}"/>' for i in range(3))}<text x="42" y="9" font-size="8" fill="{CH}" font-family="IBM Plex Sans KR">불 세기</text></g>
<rect x="0" y="80" width="22" height="22" fill="{INK}"/><rect x="4" y="84" width="6" height="6" fill="#fff"/><rect x="12" y="92" width="6" height="6" fill="#fff"/><text x="28" y="94" font-size="8" fill="{CH}" font-family="IBM Plex Sans KR">조리 영상</text></g>
<g transform="translate(166,160) skewY(-18)">{flask(0,-40,0.5,M,INK)}<text x="34" y="-8" font-size="13" font-weight="900" fill="{INK}">안주랩</text></g>
<text x="150" y="285" font-size="10" text-anchor="middle" fill="{CH}" font-family="IBM Plex Sans KR">매장 · 포장 같은 패키지, 메뉴마다 띠지 색만 동일</text></svg>'''
card=f'''<svg viewBox="0 0 300 300" width="100%" {KF}><rect width="300" height="300" fill="#F1F2F2"/>
<rect x="40" y="30" width="220" height="240" rx="6" fill="#fff" stroke="{LG}"/><rect x="40" y="30" width="220" height="40" rx="6" fill="{INK}"/><rect x="40" y="60" width="220" height="10" fill="{INK}"/>
<text x="56" y="56" font-size="14" font-weight="900" fill="#fff">이렇게 구워요</text><text x="244" y="56" font-size="11" fill="{AMB}" text-anchor="end" font-weight="700">10:00</text>
{''.join(f'<circle cx="68" cy="{104+i*52}" r="14" fill="{M}"/><text x="68" y="{109+i*52}" font-size="14" font-weight="900" fill="#fff" text-anchor="middle">{i+1}</text><text x="92" y="{100+i*52}" font-size="12.5" font-weight="700" fill="{INK}">{t}</text><text x="92" y="{116+i*52}" font-size="10" fill="{G}" font-family="IBM Plex Sans KR">{d}</text>' for i,(t,d) in enumerate([('철판 달구기','인덕션 6단 · 1분'),('재료 넣고 볶기','봉투 A → B 순서 · 6분'),('소스 · 마무리','봉투 C · 3분, 불 끄고 찰칵')]))}
<line x1="56" y1="244" x2="244" y2="244" stroke="{FOG}"/><text x="56" y="260" font-size="10" fill="{CH}" font-family="IBM Plex Sans KR">마음에 들면 같은 키트를 포장해 가세요</text></svg>'''
feed=f'''<svg viewBox="0 0 300 300" width="100%" {KF}><rect width="300" height="300" fill="#F1F2F2"/>
{''.join(f'<rect x="{30+i*82}" y="{30+j*82}" width="78" height="78" fill="{[CH,"#C9CFCE",M,"#B9C0BF",INK,"#DADFDE",M,CH,"#C9CFCE"][i+j*3]}"/>' for i in range(3) for j in range(3))}
{corners(36,36,66,66,'#fff',12,3)}{corners(200,118,66,66,'#fff',12,3)}
<text x="69" y="74" font-size="10" fill="#fff" text-anchor="middle" font-weight="700">내가 만든</text><text x="233" y="74" font-size="11" fill="#fff" text-anchor="middle" font-weight="900">#안주랩</text>
<text x="151" y="156" font-size="10" fill="#fff" text-anchor="middle" font-weight="700">이달의 베스트</text>
<text x="150" y="290" font-size="10" text-anchor="middle" fill="{CH}" font-family="IBM Plex Sans KR">SNS: 손님 사진 + 프레임 코너, 마젠타는 세 칸에 한 번</text></svg>'''
# naming table
names=[('안주랩','ANJU LAB','안주 + 실험실(Lab). 직접 만들어 보는 술자리','5','4','4','중',True),
('굽고가','GUPGOGA','굽고 · 가져가고. 핵심 행동 두 개를 그대로 이름에','4','5','3','중',False),
('키트앤잔','KIT &amp; JAN','키트 + 잔. 밀키트와 술의 결합을 직설적으로','3','4','4','중',False),
('술상공방','SULSANG GONGBANG','술상을 직접 만드는 공방. 따뜻하고 한국적','4','3','3','중',False),
('손안주','SON ANJU','손으로 만드는 안주. 짧고 정감 있음','4','3','4','높음',False)]
NT='<table><tr><th>후보</th><th>영문</th><th>의미</th><th>기억성</th><th>컨셉 전달</th><th>확장성</th><th>상표 위험</th></tr>'
for n,e,m,a,b,c,r,hl in names:
    NT+=f'<tr><td>{"<b class=g>" if hl else "<b>"}{n}</b></td><td style="font-size:11px;color:var(--mute)">{e}</td><td>{m}</td><td>{a}</td><td>{b}</td><td>{c}</td><td>{r}</td></tr>'
NT+='</table><div class="note">점수(1~5)는 정성 평가입니다. 상표 위험은 일반명칭 포함 정도로 본 추정이며, KIPRIS 검색 전입니다. ‘손안주’는 일반적 표현에 가까워 식별력이 가장 약할 것으로 봅니다.</div>'
sec=f'''
<section id="s14">
  <div class="sh"><span class="no">14</span><h2>브랜드 제안</h2><span class="en">BRAND</span></div>
<div class="sbody"><div class="sc">
  <div class="msg">이름은 <b class="g">‘안주랩(ANJU LAB)’</b>을 그대로 정식 브랜드로 권합니다.<br>심볼은 <b class="g">플라스크 속 철판</b>, 한 줄로는 ‘오늘 안주는 내가 만든다’.</div>
  <p>브랜드는 매장 간판, 키트 패키지, 손님이 올리는 사진 세 곳에서 같은 얼굴로 보여야 합니다. 그래서 <b>짧고</b>, <b>소리 내어 읽기 쉽고</b>, <b>키트 상품명으로도 쓸 수 있는</b> 이름을 기준으로 다섯 후보를 비교했습니다. ‘안주랩’은 ‘직접 만들어 보는 곳’이라는 컨셉이 이름에 들어 있고, 매장(안주랩) · 키트(안주랩 키트) · 온라인(안주랩 홈)으로 넓히기 좋습니다.</p>
  <h4 class="h4">네이밍 후보 비교</h4>{NT}
  <h4 class="h4">브랜드 구조</h4>
  <table><tr><th style="width:150px">층위</th><th>이름</th><th>역할</th></tr>
  <tr><td><b class="g">마스터 브랜드</b></td><td><b>안주랩</b></td><td>매장 · 법인 · SNS 계정</td></tr>
  <tr><td>제품 라인</td><td>안주랩 키트 (시그니처 · 시즌)</td><td>매장 판매 · 포장 · 온라인 키트. 띠지 색과 번호로 구분 (예: LAB 01 철판 곱창)</td></tr>
  <tr><td>채널</td><td>안주랩 홈</td><td>온라인 주문 · 정기 배송 (확장기)</td></tr>
  <tr><td>슬로건</td><td colspan="2"><b>오늘 안주는 내가 만든다</b> · 보조: 고르고, 굽고, 찍고, 가져가고</td></tr></table>
  <h4 class="h4">로고 도안 (3가지 방향)</h4>
  <div class="prow c3"><figure class="ph">{A}<figcaption><b class="g">A 플라스크 (추천)</b> — 실험실 플라스크 안에 철판 줄무늬와 불꽃. ‘직접 만들어 본다’를 한눈에</figcaption></figure>
  <figure class="ph">{B}<figcaption><b>B 키트 박스</b> — 네모난 키트 상자와 젓가락. 앱 아이콘 · 스티커에 강함</figcaption></figure>
  <figure class="ph">{C}<figcaption><b>C 뷰파인더</b> — 카메라 프레임 코너. 포토 스팟 · SNS 보조 그래픽으로 활용</figcaption></figure></div>
  <p>A를 메인 로고로, C의 <b>프레임 코너</b>를 보조 그래픽으로 함께 쓰는 조합을 권합니다. 간판 · 패키지에는 A, 포토 테이블 · 인스타그램에는 C를 씁니다.</p>
  <h4 class="h4">심볼 활용 규칙</h4>{mono}
  <h4 class="h4">컬러 시스템</h4>{P}
  <div class="note">마젠타는 로고와 핵심 강조에만, 앰버는 불 세기 · 조리 시간 아이콘에만 씁니다. 매장 실내는 차콜 · 그레이 위주로 두어 음식 색이 사진에서 가장 돋보이게 합니다.</div>
  <h4 class="h4">서체</h4>
  <table><tr><th style="width:150px">용도</th><th>서체 (예시)</th><th>이유</th></tr>
  <tr><td>로고 · 간판 · 키트 이름</td><td style="font-family:'Noto Sans KR';font-weight:900;font-size:16px">본고딕 Black · 안주랩</td><td>멀리서도 읽히는 굵은 고딕. 무료(OFL)</td></tr>
  <tr><td>본문 · 메뉴 설명 · 조리 순서</td><td style="font-family:'IBM Plex Sans KR'">IBM Plex Sans KR · 2인 10분 3단계</td><td>숫자 가독성이 좋아 시간 · 가격 표기에 적합. 무료(OFL)</td></tr></table>
  <h4 class="h4">적용 예시</h4>
  <div class="prow c2"><figure class="ph">{store}<figcaption>매장 외관 — 잉크색 간판 띠 + 밖에서 보이는 키트 쇼케이스</figcaption></figure>
  <figure class="ph">{kit}<figcaption>키트 패키지 — 흰 상자 + 마젠타 띠지, 인원 · 시간 · 단계 · 불 세기 · QR 영상</figcaption></figure></div>
  <div class="prow c2"><figure class="ph">{card}<figcaption>테이블 조리 카드 — 3단계 · 타이머. ‘불 끄고 찰칵’까지가 한 과정</figcaption></figure>
  <figure class="ph">{feed}<figcaption>SNS 피드 — 손님 사진 중심, 프레임 코너와 #안주랩 해시태그</figcaption></figure></div>
  <div class="note">도안은 방향을 보여 주기 위한 시안입니다. 실제 로고는 디자이너 작업과 상표 검색을 거쳐 확정합니다.</div>
  <h4 class="h4">말투 (Tone of voice)</h4>
  <table><tr><th style="width:150px">원칙</th><th>이렇게</th><th>이렇게 말고</th></tr>
  <tr><td>짧게, 동사로</td><td>골라요 · 구워요 · 찍어요</td><td>최상의 식재료로 구성된 프리미엄 밀키트</td></tr>
  <tr><td>손님이 주인공</td><td>오늘 안주는 당신 작품</td><td>셰프의 손맛을 그대로</td></tr>
  <tr><td>숫자로 안심</td><td>2인 · 10분 · 3단계 · 실패 시 다시 드려요</td><td>누구나 쉽게 만들 수 있어요</td></tr></table>
  <div class="box"><b>다음 단계</b> ① KIPRIS에서 후보 5개 동일 · 유사 상표 검색 → ② 43류(주점 · 음식점) · 29 · 30류(밀키트 등 가공식품) · 35류(판매) 출원 검토 → ③ 도메인 · 인스타그램 계정 선점 → ④ 디자이너와 로고 확정(팝업 전).</div>
</div><aside class="rail"><div class="rt">근거 데이터</div>
<div class="card"><h3>네이밍 종합 점수 <span class="tag">가정</span></h3><svg viewBox="0 0 340 124" width="100%" {PF}>{''.join(f'<text x="70" y="{k*24+15}" font-size="11" text-anchor="end" fill="{INK}">{n}</text><rect x="78" y="{k*24+4}" width="{v/15*200:.0f}" height="14" fill="{M if k==0 else G}"/><text x="{84+v/15*200:.0f}" y="{k*24+15}" font-size="11" font-weight="700" fill="{M if k==0 else INK}">{v}/15</text>' for k,(n,v) in enumerate([('안주랩',13),('굽고가',12),('키트앤잔',11),('손안주',11),('술상공방',10)]))}</svg><div class="src"><span class="tag">가정</span> 기억성 + 컨셉 전달 + 확장성 합계, 정성 평가</div></div>
<div class="card"><h3>왜 사진이 브랜드인가</h3><div class="kpis"><div class="kpi"><div class="v g">56.6%</div><div class="l">SNS 매일 이용</div><div class="s"></div></div><div class="kpi"><div class="v">1위</div><div class="l">인스타그램</div><div class="s">국내 SNS 이용</div></div></div><div class="src"><span class="ofc">공식</span> 과기정통부 2025 부가통신사업 실태조사(보도 인용)</div></div>
<div class="card"><h3>상표 출원 체크리스트</h3><ul class="rl"><li>‘안주’ · ‘LAB’은 흔한 말 → 결합 상표의 식별력 검토</li><li>43류 주점 · 음식점 서비스</li><li>29 · 30류 밀키트 · 소스 등 가공식품</li><li>35류 판매 · 온라인 쇼핑몰</li><li>로고(도형)는 문자와 별도 출원 검토</li></ul><div class="src">니스 국제분류 기준 · 일반 정보이며 변리사 검토 필요</div></div>
<div class="card"><h3>브랜드가 닿는 곳 (손님 동선)</h3><ul class="rl"><li>간판 · 쇼케이스 → 들어올 이유</li><li>키트 띠지 · 조리 카드 → 실패 없는 경험</li><li>포토 테이블 · 프레임 → 올릴 사진</li><li>포장 상자 · 스티커 → 집에서 다시</li></ul><div class="src">05장 고객 여정 기준</div></div>
</aside></div>
</section>
'''
a=s.index('</main>'); s=s[:a]+sec+'\n'+s[a:]
s=s.replace('<a href="#s13"><b>13</b>프랜차이즈</a>','<a href="#s13"><b>13</b>프랜차이즈</a>\n  <a href="#s14"><b>14</b>브랜드 제안</a>')
s=s.replace('기획서 v1.1 ·','기획서 v1.2 ·')
s=s.replace('figure.ph{margin:12px 0}','figure.ph{margin:12px 0}\nfigure.ph figcaption{font-size:11.5px;color:var(--sub);margin-top:5px;line-height:1.5}',1) if 'figure.ph figcaption' not in s else s
open(dst,'w').write(s); print('ok')
