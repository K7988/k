import sys,re
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
M='#D6246E'; INK='#1B2A2F'; CH='#3A4648'; G='#7F8A88'; LG='#CDD3D2'; FOG='#E3E6E6'; WW='#FAF8F5'; AMB='#F2A33A'
KF='font-family="Noto Sans KR, sans-serif"'; PF='font-family="IBM Plex Sans KR, sans-serif"'
# ---------- concept + name replacement in existing body
R=[('가칭 「안주랩」 — 고르고, 굽고, 찍고, 가져가는 셀프 안주 바','가칭 「C FIVE 씨파이브」 — 고르고, 요리하고, 찍고, 마시고, 가져가는 밀키트 바'),
('고르고, 굽고, 찍고, 가져가는','고르고, 요리하고, 찍고, 마시고, 가져가는'),
('셀프 안주 바','밀키트 바 · C FIVE'),
('밀키트를 고르고 · 테이블에서 직접 굽고 · 사진으로 남기고 · 집으로 가져가는','밀키트를 고르고 · 테이블에서 직접 요리하고 · 사진으로 남기고 · 함께 마시고 · 집으로 가져가는'),
('alt="굽고"','alt="요리하고"'),('<b>굽고</b>','<b>요리하고</b>'),
('밀키트 술집 사업기획서 — 안주랩','밀키트 술집 사업기획서 — C FIVE'),
('ANJU LAB','C FIVE')]
for a,b in R: s=s.replace(a,b)
for a,b in [('안주랩은','씨파이브는'),('안주랩이','씨파이브가'),('안주랩을','씨파이브를'),('안주랩과','씨파이브와'),('안주랩으로','씨파이브로'),('안주랩','씨파이브')]: s=s.replace(a,b)
s=s.replace('기획서 v1.1 ·','기획서 v2.1 ·')
# ---------- graphics
def panC(x,y,sc=1,c=M,num=INK,handle=INK,steam=True):
    o=f'<g transform="translate({x},{y}) scale({sc})">'
    if steam: o+=f'<path d="M30 6 q-4 5 0 10 q4 5 0 10 M42 2 q-4 5 0 10 q4 5 0 10" fill="none" stroke="{G}" stroke-width="2.6" stroke-linecap="round"/>'
    o+=f'<path d="M64.6 39.6 A26 26 0 1 0 64.6 70.4" fill="none" stroke="{c}" stroke-width="11" stroke-linecap="round"/>'
    o+=f'<line x1="15" y1="55" x2="-14" y2="55" stroke="{handle}" stroke-width="8" stroke-linecap="round"/>'
    o+=f'<text x="42" y="66" font-size="27" font-weight="900" fill="{num}" text-anchor="middle" {KF}>5</text></g>'
    return o
def corners(x,y,w,h,c=M,l=22,sw=5):
    return f'<path d="M{x} {y+l} V{y} H{x+l} M{x+w-l} {y} H{x+w} V{y+l} M{x+w} {y+h-l} V{y+h} H{x+w-l} M{x+l} {y+h} H{x} V{y+h-l}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="square"/>'
def icon(k,x,y,c=INK,a=M):
    st=f'fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
    g=[f'<rect x="6" y="14" width="34" height="28" rx="3" {st}/><path d="M6 22 H40" {st}/><path d="M15 31 l5 5 l10 -10" fill="none" stroke="{a}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>',
       f'<circle cx="26" cy="24" r="13" {st}/><path d="M13 24 H1" {st}/><path d="M13 47 q-2 -4 1 -7 q1 3 3 3 q1 -3 -1 -5 q5 3 2 9z M24 47 q-2 -4 1 -7 q1 3 3 3 q1 -3 -1 -5 q5 3 2 9z" fill="{a}"/>',
       f'<rect x="4" y="14" width="40" height="28" rx="4" {st}/><path d="M15 14 l3 -5 h12 l3 5" {st}/><circle cx="24" cy="28" r="8" fill="none" stroke="{a}" stroke-width="3.4"/>',
       f'<path d="M8 8 l4 22 q2 6 8 5 l0 0 q5 -2 4 -8 l-4 -21 z" {st}/><path d="M40 8 l-4 22 q-2 6 -8 5 q-5 -2 -4 -8 l4 -21 z" {st}/><path d="M20 35 v10 M28 35 v10 M15 46 h10 M23 46 h10" {st}/><path d="M24 3 v-0 M18 2 l2 3 M30 2 l-2 3" stroke="{a}" stroke-width="3" stroke-linecap="round"/>',
       f'<path d="M8 18 h32 l-3 28 h-26 z" {st}/><path d="M17 18 v-5 q7 -9 14 0 v5" {st}/><rect x="16" y="26" width="16" height="9" fill="{a}"/>'][k]
    return f'<g transform="translate({x},{y})">{g}</g>'
ACT=[('Choose','고르고','키트 쇼케이스'),('Cook','요리하고','테이블 조리 10분'),('Capture','찍고','포토 테이블'),('Cheers','마시고','셀프 주류'),('Carry','가져가고','같은 키트 포장')]
steps=f'<svg viewBox="0 0 640 150" width="100%" {KF}>'
for k,(e,kr,d) in enumerate(ACT):
    x=k*128
    steps+=f'<rect x="{x+4}" y="4" width="118" height="140" rx="8" fill="{"#fff" if k else "#fff"}" stroke="{LG}"/>{icon(k,x+40,14)}<text x="{x+63}" y="88" font-size="20" font-weight="900" fill="{M}" text-anchor="middle">C<tspan fill="{INK}" font-size="14">{e[1:]}</tspan></text><text x="{x+63}" y="110" font-size="13" font-weight="700" fill="{INK}" text-anchor="middle">{kr}</text><text x="{x+63}" y="130" font-size="10.5" fill="{G}" text-anchor="middle" {PF}>{d}</text>'
    if k<4: steps+=f'<path d="M{x+122} 74 l6 0" stroke="{M}" stroke-width="2"/>'
steps+='</svg>'
A=f'''<svg viewBox="0 0 280 170" width="100%" {KF}><rect width="280" height="170" fill="#fff"/>{panC(30,30,1.15)}
<text x="124" y="92" font-size="40" font-weight="900" fill="{INK}" letter-spacing="-.5">C FIVE</text>
<text x="126" y="118" font-size="14" font-weight="700" fill="{M}" letter-spacing="3">씨파이브</text>
<text x="126" y="138" font-size="7.2" fill="{G}" letter-spacing=".4" {PF}>CHOOSE·COOK·CAPTURE·CHEERS·CARRY</text></svg>'''
B=f'''<svg viewBox="0 0 280 170" width="100%" {KF}><rect width="280" height="170" fill="#fff"/>
{''.join(f'<path d="M{48+k*46+16} {64} A18 18 0 1 0 {48+k*46+16} {92}" fill="none" stroke="{M if k==4 else INK}" stroke-width="{7}" stroke-linecap="round" transform="rotate({-k*9} {48+k*46} 78)"/>' for k in range(5))}
<text x="140" y="134" font-size="14" font-weight="900" fill="{INK}" text-anchor="middle" letter-spacing="6">C FIVE</text><text x="140" y="152" font-size="9.5" fill="{G}" text-anchor="middle" {PF}>다섯 번 돌아가는 C = 다섯 단계</text></svg>'''
C=f'''<svg viewBox="0 0 280 170" width="100%" {KF}><rect width="280" height="170" fill="{INK}"/>
<g transform="translate(140,76)">{''.join(f'<path d="M0 0 L{50*__import__("math").cos(__import__("math").radians(-90+k*72)):.1f} {50*__import__("math").sin(__import__("math").radians(-90+k*72)):.1f} A50 50 0 0 1 {50*__import__("math").cos(__import__("math").radians(-90+(k+1)*72)):.1f} {50*__import__("math").sin(__import__("math").radians(-90+(k+1)*72)):.1f} Z" fill="{M if k==0 else CH}" stroke="{INK}" stroke-width="3"/>' for k in range(5))}<circle r="24" fill="{INK}"/><text y="10" font-size="28" font-weight="900" fill="#fff" text-anchor="middle">C</text></g>
<text x="140" y="152" font-size="12" font-weight="900" fill="#fff" text-anchor="middle" letter-spacing="5">C FIVE</text></svg>'''
mono=f'''<svg viewBox="0 0 560 120" width="100%" style="max-width:600px" {KF}>
<rect width="140" height="120" fill="#fff" stroke="{LG}"/>{panC(30,6,0.95)}<text x="70" y="112" font-size="10" text-anchor="middle" fill="{G}" {PF}>심볼 단독</text>
<rect x="140" width="140" height="120" fill="{INK}"/>{panC(170,6,0.95,M,'#fff','#fff')}<text x="210" y="112" font-size="10" text-anchor="middle" fill="#fff" fill-opacity=".7" {PF}>어두운 바탕</text>
<rect x="280" width="140" height="120" fill="{M}"/>{panC(310,6,0.95,'#fff','#fff','#fff')}<text x="350" y="112" font-size="10" text-anchor="middle" fill="#fff" {PF}>브랜드 컬러 바탕</text>
<rect x="420" width="140" height="120" fill="#fff" stroke="{LG}"/>{panC(450,6,0.95,INK,INK,INK,False)}<text x="490" y="112" font-size="10" text-anchor="middle" fill="{G}" {PF}>1도 인쇄 (스티커 · 도장)</text></svg>'''
pal=[(M,'씨파이브 마젠타','#D6246E','로고 · 핵심 강조 · 키트 띠','#fff'),(INK,'잉크','#1B2A2F','글자 · 간판 바탕','#fff'),(CH,'그릴 차콜','#3A4648','테이블 · 철판 · 보조','#fff'),(FOG,'포그 그레이','#E3E6E6','배경 · 쇼케이스','#1B2A2F'),(WW,'키트 화이트','#FAF8F5','패키지 바탕','#1B2A2F'),(AMB,'불꽃 앰버','#F2A33A','불 세기 · 조리 시간 아이콘만','#1B2A2F')]
P=f'<svg viewBox="0 0 600 110" width="100%" {PF}>'
for k,(c,n,h,u,tc) in enumerate(pal):
    x=k*100
    P+=f'<rect x="{x}" y="0" width="96" height="70" fill="{c}" stroke="{LG if c in (WW,FOG) else c}"/><text x="{x+8}" y="20" font-size="11" font-weight="600" fill="{tc}">{n}</text><text x="{x+8}" y="60" font-size="10" fill="{tc}">{h}</text><text x="{x}" y="88" font-size="9.5" fill="{CH}">{u.split(" · ")[0]}</text><text x="{x}" y="102" font-size="9.5" fill="{G}">{" · ".join(u.split(" · ")[1:])}</text>'
P+='</svg>'
store=f'''<svg viewBox="0 0 420 300" width="100%" {KF}><rect width="420" height="300" fill="#F1F2F2"/>
<rect x="30" y="40" width="360" height="240" fill="#fff" stroke="{LG}"/><rect x="30" y="40" width="360" height="58" fill="{INK}"/>{panC(44,40,0.6,M,'#fff','#fff',False)}
<text x="100" y="80" font-size="26" font-weight="900" fill="#fff">C FIVE</text><text x="208" y="78" font-size="10.5" fill="#fff" fill-opacity=".8" letter-spacing="1">씨파이브 · 밀키트 바</text>
<rect x="50" y="116" width="190" height="150" fill="#DDE3E2"/><g fill="#fff" stroke="{LG}">{''.join(f'<rect x="{62+i*44}" y="{128+j*44}" width="36" height="34"/>' for i in range(4) for j in range(3))}</g>
<g>{''.join(f'<rect x="{66+i*44}" y="{150+j*44}" width="28" height="8" fill="{M}"/>' for i in range(4) for j in range(3))}</g>
<text x="145" y="285" font-size="10" text-anchor="middle" fill="{CH}" {PF}>C1 Choose — 밖에서 보이는 키트 쇼케이스</text>
<rect x="262" y="116" width="110" height="150" fill="{CH}"/><rect x="262" y="116" width="110" height="18" fill="{M}"/><text x="317" y="129" font-size="10" fill="#fff" text-anchor="middle" font-weight="700">오늘의 키트 6</text>
<circle cx="350" cy="200" r="3" fill="#fff"/><text x="317" y="285" font-size="10" text-anchor="middle" fill="{CH}" {PF}>입구</text></svg>'''
kit=f'''<svg viewBox="0 0 300 300" width="100%" {KF}><rect width="300" height="300" fill="#F1F2F2"/>
<path d="M60 90 L150 60 L240 90 L150 120 Z" fill="#EFECE6" stroke="{LG}"/><path d="M60 90 L150 120 V250 L60 220 Z" fill="{WW}" stroke="{LG}"/><path d="M150 120 L240 90 V220 L150 250 Z" fill="#EDEAE4" stroke="{LG}"/>
<path d="M60 150 L150 180 V200 L60 170 Z" fill="{M}"/><path d="M150 180 L240 150 V170 L150 200 Z" fill="#B81E5D"/>
<g transform="translate(72,104) skewY(18)"><text x="0" y="0" font-size="9" font-weight="700" fill="{M}" {PF}>C5 KIT No.01</text><text x="0" y="16" font-size="13" font-weight="900" fill="{INK}">철판 곱창 볶음</text><text x="0" y="31" font-size="9" fill="{CH}" {PF}>2인 · 10분 · 3단계</text>
<g transform="translate(0,72)">{''.join(f'<path d="M{i*13} 10 q-3 -5 1 -9 q1 4 3 5 q2 -3 0 -6 q6 4 2 10z" fill="{AMB if i<2 else LG}"/>' for i in range(3))}<text x="42" y="9" font-size="8" fill="{CH}" {PF}>불 세기</text></g>
<rect x="0" y="88" width="22" height="22" fill="{INK}"/><rect x="4" y="92" width="6" height="6" fill="#fff"/><rect x="12" y="100" width="6" height="6" fill="#fff"/><text x="28" y="102" font-size="8" fill="{CH}" {PF}>조리 영상</text></g>
<g transform="translate(160,150) skewY(-18)">{panC(0,-46,0.42,M,INK,INK,False)}<text x="40" y="-12" font-size="14" font-weight="900" fill="{INK}">C FIVE</text></g>
<text x="150" y="285" font-size="10" text-anchor="middle" fill="{CH}" {PF}>C5 Carry — 매장 · 포장 같은 패키지, 키트 번호로 구분</text></svg>'''
card=f'''<svg viewBox="0 0 300 300" width="100%" {KF}><rect width="300" height="300" fill="#F1F2F2"/>
<rect x="40" y="30" width="220" height="240" rx="6" fill="#fff" stroke="{LG}"/><rect x="40" y="30" width="220" height="40" rx="6" fill="{INK}"/><rect x="40" y="60" width="220" height="10" fill="{INK}"/>
<text x="56" y="56" font-size="14" font-weight="900" fill="#fff">C2 Cook</text><text x="244" y="56" font-size="11" fill="{AMB}" text-anchor="end" font-weight="700">10:00</text>
{''.join(f'<circle cx="68" cy="{104+i*52}" r="14" fill="{M}"/><text x="68" y="{109+i*52}" font-size="14" font-weight="900" fill="#fff" text-anchor="middle">{i+1}</text><text x="92" y="{100+i*52}" font-size="12.5" font-weight="700" fill="{INK}">{t}</text><text x="92" y="{116+i*52}" font-size="10" fill="{G}" {PF}>{d}</text>' for i,(t,d) in enumerate([('철판 달구기','인덕션 6단 · 1분'),('재료 넣고 볶기','봉투 A → B 순서 · 6분'),('소스 · 마무리','봉투 C · 3분, 불 끄고 C3 찰칵')]))}
<line x1="56" y1="244" x2="244" y2="244" stroke="{FOG}"/><text x="56" y="260" font-size="10" fill="{CH}" {PF}>마음에 들면 같은 키트를 C5 포장으로</text></svg>'''
feed=f'''<svg viewBox="0 0 300 300" width="100%" {KF}><rect width="300" height="300" fill="#F1F2F2"/>
{''.join(f'<rect x="{30+i*82}" y="{30+j*82}" width="78" height="78" fill="{[CH,"#C9CFCE",M,"#B9C0BF",INK,"#DADFDE",M,CH,"#C9CFCE"][i+j*3]}"/>' for i in range(3) for j in range(3))}
{corners(36,36,66,66,'#fff',12,3)}{corners(200,118,66,66,'#fff',12,3)}
<text x="69" y="74" font-size="10" fill="#fff" text-anchor="middle" font-weight="700">내가 만든</text><text x="233" y="74" font-size="11" fill="#fff" text-anchor="middle" font-weight="900">#씨파이브</text>
<text x="151" y="152" font-size="10" fill="#fff" text-anchor="middle" font-weight="700">C3 Capture</text><text x="151" y="166" font-size="9" fill="#fff" fill-opacity=".8" text-anchor="middle">이달의 베스트</text>
<text x="150" y="290" font-size="10" text-anchor="middle" fill="{CH}" {PF}>SNS: 손님 사진 + 프레임 코너 + #C5 #씨파이브</text></svg>'''
names=[('C FIVE 씨파이브','C5','C1 고르고 · C2 요리하고 · C3 찍고 · C4 마시고 · C5 가져가고. 이름이 곧 이용 순서','4','5','4','중상',True),
('만들술','—','‘만들 술(자리)’ 말장난. 직접 만들고 마신다는 뜻','5','4','3','중',False),
('오고 (5GO)','5GO','다섯 개의 ‘-고’ + “오고”. 말로 부르기 쉬움','5','4','3','중',False),
('안주상회','—','안주 파는 동네 가게. 레트로 · 포장 판매와 어울림','4','3','3','중상',False)]
NT='<table><tr><th>후보</th><th>약칭</th><th>구성</th><th>기억성</th><th>컨셉 전달</th><th>확장성</th><th>상표 위험</th></tr>'
for n,e,m,a,b,c,r,hl in names:
    NT+=f'<tr><td>{"<b class=g>" if hl else "<b>"}{n}</b></td><td style="font-size:11px;color:var(--mute)">{e}</td><td>{m}</td><td>{a}</td><td>{b}</td><td>{c}</td><td>{r}</td></tr>'
NT+='</table><div class="note">점수(1~5)는 정성 평가입니다. 기존 가칭 ‘안주랩’은 안랩(보안 회사)이 연상되고 ‘OO랩’이 젊은 층에 식상하다는 판단으로 후보에서 뺐습니다. ‘C5’처럼 짧은 문자 · 숫자 조합은 상표 식별력이 약할 수 있어 로고와 결합해 출원하는 것을 전제로 했습니다. 모두 KIPRIS 검색 전입니다.</div>'
REV='<table><tr><th style="width:120px">C</th><th>손님 경험</th><th>매장에서 생기는 것</th><th>08장 매출 구조와 연결</th></tr>'
for c,ex,res,rv in [('C1 Choose 고르고','쇼케이스에서 키트 고르기','키트 매출 · 객단가','키트 8,000원 (B 모델)'),('C2 Cook 요리하고','테이블에서 10분 조리','체류 시간 · 재미','테이블 이용료 4,000원'),('C3 Capture 찍고','포토 테이블 · 프레임에서 촬영','무료 홍보 (SNS 게시물)','마케팅비 절감'),('C4 Cheers 마시고','셀프 주류 · 키트 페어링','주류 매출','주류 · 사이드 11,000원'),('C5 Carry 가져가고','먹어 본 키트 포장','매장 밖 매출 · 재구매','포장 매출 15~20%')]:
    REV+=f'<tr><td><b class="g">{c.split(" ")[0]}</b> {" ".join(c.split(" ")[1:])}</td><td>{ex}</td><td>{res}</td><td>{rv}</td></tr>'
REV+='</table>'
sec=f'''
<section id="s14">
  <div class="sh"><span class="no">14</span><h2>브랜드 제안</h2><span class="en">BRAND</span></div>
<div class="sbody"><div class="sc">
  <div class="msg">컨셉은 <b class="g">고르고 · 요리하고 · 찍고 · 마시고 · 가져가고</b>.<br>다섯 동작의 영어 앞글자 C를 모은 <b class="g">C FIVE (씨파이브, C5)</b>를 브랜드로 제안합니다.</div>
  <p>손님이 매장에서 하는 다섯 가지 행동을 영어로 바꾸면 <b>Choose · Cook · Capture · Cheers · Carry</b>로, 모두 <b class="g">C</b>로 시작합니다. 그래서 이름을 <b>C FIVE(C5)</b>로 정하면 이름 자체가 이용 방법 설명서가 됩니다. 매장 동선, 메뉴판, 키트 번호, SNS 해시태그까지 C1~C5로 같은 순서를 쓰면 손님은 처음 와도 무엇을 할지 바로 압니다.</p>
  <h4 class="h4">컨셉: 다섯 개의 C</h4>{steps}
  <h4 class="h4">다섯 개의 C = 다섯 개의 매출 · 홍보 포인트</h4>{REV}
  <h4 class="h4">네이밍 후보 비교</h4>{NT}
  <h4 class="h4">이름 쓰는 원칙: 공식은 깔끔하게, 별명은 손님 몫</h4>
  <table><tr><th style="width:150px">구분</th><th>쓰는 것</th><th>이유</th></tr>
  <tr><td><b class="g">공식 표기</b></td><td><b>C FIVE · C5 · 씨파이브</b></td><td>간판 · 메뉴 · 상표 · 투자 자료 · 가맹 자료는 모두 이 표기만</td></tr>
  <tr><td>손님 별명</td><td>‘씨파’ 등 손님이 부르는 줄임말</td><td>막지 않되 회사 계정 · 광고에서 먼저 쓰지 않음. 대학가에서 자연스럽게 퍼지는 입소문 효과만 받음</td></tr>
  <tr><td>회사가 쓰는 유머</td><td>“오늘 C 몇 개 했어?” · “C5까지 가야 진짜 끝” · C5 완주 스탬프</td><td>B급 감성은 살리되 욕설 연상 없이</td></tr>
  <tr><td>해시태그</td><td>#C5 · #씨파이브 · #C5완주</td><td>우리가 가질 수 있는 태그. 욕설 연상 태그는 다른 게시물과 섞이고 노출이 제한될 수 있음</td></tr>
  <tr><td>쓰지 않는 것</td><td>‘씨파’ 한글 상표 출원 · 광고 문구 · 간판</td><td>상표법상 공서양속 위반으로 거절될 수 있고, 광고 · 플랫폼 심사, 주류 매장 이미지, 가맹 · 유통 확장에 부담</td></tr></table>
  <h4 class="h4">브랜드 구조</h4>
  <table><tr><th style="width:150px">층위</th><th>이름</th><th>역할</th></tr>
  <tr><td><b class="g">마스터 브랜드</b></td><td><b>C FIVE 씨파이브</b></td><td>매장 · 법인 · SNS 계정 (@cfive · #씨파이브는 선점 확인 필요)</td></tr>
  <tr><td>제품 라인</td><td>C5 KIT No.01~</td><td>매장 · 포장 · 온라인 공통 키트. 번호와 띠지로 구분</td></tr>
  <tr><td>공간 이름</td><td>C1 키트 마켓 · C2 쿡 테이블 · C3 포토 스팟 · C4 셀프 바 · C5 테이크아웃</td><td>매장 안내 사인을 동선 순서대로</td></tr>
  <tr><td>슬로건</td><td colspan="2"><b>한 테이블, 다섯 번의 재미</b> · 영문: Choose. Cook. Capture. Cheers. Carry.</td></tr></table>
  <h4 class="h4">로고 도안 (3가지 방향)</h4>
  <div class="prow c3"><figure class="ph">{A}<figcaption><b class="g">A 프라이팬 C (추천)</b> — C를 프라이팬으로, 안에 숫자 5. 요리하는 술집이라는 점이 한눈에</figcaption></figure>
  <figure class="ph">{B}<figcaption><b>B 다섯 개의 C</b> — 조금씩 돌아가는 C 다섯 개 = 다섯 단계. 마지막(가져가고)만 마젠타</figcaption></figure>
  <figure class="ph">{C}<figcaption><b>C 다섯 조각 접시</b> — 접시 · 타이머를 다섯 조각으로. 앱 아이콘 · 스탬프 카드에 적합</figcaption></figure></div>
  <p>A를 메인 로고로, B의 <b>C 다섯 개</b>를 매장 동선 안내와 키트 단계 표시에 보조 그래픽으로 씁니다. 사진 프레임 코너는 C3 포토 스팟에서 그대로 활용합니다.</p>
  <h4 class="h4">심볼 활용 규칙</h4>{mono}
  <h4 class="h4">컬러 시스템</h4>{P}
  <div class="note">마젠타는 로고와 핵심 강조에만, 앰버는 불 세기 · 조리 시간 아이콘에만 씁니다. 실내는 차콜 · 그레이 위주로 두어 음식 색이 사진에서 가장 돋보이게 합니다.</div>
  <h4 class="h4">서체</h4>
  <table><tr><th style="width:150px">용도</th><th>서체 (예시)</th><th>이유</th></tr>
  <tr><td>로고 · 간판 · 키트 이름</td><td style="font-family:'Noto Sans KR';font-weight:900;font-size:16px">본고딕 Black · C FIVE</td><td>멀리서도 읽히는 굵은 고딕. 무료(OFL)</td></tr>
  <tr><td>본문 · 메뉴 · 조리 순서</td><td style="font-family:'IBM Plex Sans KR'">IBM Plex Sans KR · 2인 10분 3단계</td><td>숫자 가독성이 좋아 시간 · 가격 표기에 적합. 무료(OFL)</td></tr></table>
  <h4 class="h4">적용 예시</h4>
  <div class="prow c2"><figure class="ph">{store}<figcaption>매장 외관 — 잉크색 간판 띠 + 밖에서 보이는 키트 쇼케이스</figcaption></figure>
  <figure class="ph">{kit}<figcaption>키트 패키지 — C5 KIT 번호, 인원 · 시간 · 단계 · 불 세기 · QR 영상</figcaption></figure></div>
  <div class="prow c2"><figure class="ph">{card}<figcaption>테이블 조리 카드 — C2 Cook 3단계 · 타이머, 마지막은 C3 찰칵</figcaption></figure>
  <figure class="ph">{feed}<figcaption>SNS 피드 — 손님 사진 중심, 프레임 코너와 #씨파이브</figcaption></figure></div>
  <div class="note">도안은 방향을 보여 주기 위한 시안입니다. 실제 로고는 디자이너 작업과 상표 검색을 거쳐 확정합니다.</div>
  <h4 class="h4">말투 (Tone of voice)</h4>
  <table><tr><th style="width:150px">원칙</th><th>이렇게</th><th>이렇게 말고</th></tr>
  <tr><td>짧게, 동사로</td><td>골라요 · 요리해요 · 찍어요 · 마셔요 · 가져가요</td><td>최상의 식재료로 구성된 프리미엄 밀키트</td></tr>
  <tr><td>손님이 주인공</td><td>오늘 안주는 당신 작품</td><td>셰프의 손맛을 그대로</td></tr>
  <tr><td>숫자로 안심</td><td>C1~C5 · 2인 · 10분 · 3단계</td><td>누구나 쉽게 만들 수 있어요</td></tr></table>
  <div class="box"><b>다음 단계</b> ① KIPRIS에서 C FIVE · 씨파이브 · C5 동일 · 유사 상표 검색 → ② 문자 + 로고 결합 상표로 43류(주점 · 음식점) · 29 · 30류(밀키트 등 가공식품) · 35류(판매) 출원 검토 → ③ 도메인 · 인스타그램 계정 선점 → ④ <b class="g">대학가 팝업(11장)에서 이름 반응 테스트</b>: C FIVE와 2순위(만들술)를 함께 보여 주고, 손님이 실제로 부르는 이름 · SNS 게시물 수 · ‘가 보고 싶다’ 응답을 비교 → ⑤ 디자이너와 로고 확정. 검색이나 테스트 결과가 나쁘면 2순위로 진행.</div>
</div><aside class="rail"><div class="rt">근거 데이터</div>
<div class="card"><h3>네이밍 종합 점수 <span class="tag">가정</span></h3><svg viewBox="0 0 340 100" width="100%" {PF}>{''.join(f'<text x="92" y="{k*24+15}" font-size="11" text-anchor="end" fill="{INK}">{n}</text><rect x="100" y="{k*24+4}" width="{v/15*170:.0f}" height="14" fill="{M if k==0 else G}"/><text x="{106+v/15*170:.0f}" y="{k*24+15}" font-size="11" font-weight="700" fill="{M if k==0 else INK}">{v}/15</text>' for k,(n,v) in enumerate([('C FIVE',13),('만들술',12),('오고 5GO',12),('안주상회',10)]))}</svg><div class="src"><span class="tag">가정</span> 기억성 + 컨셉 전달 + 확장성 합계, 정성 평가</div></div>
<div class="card"><h3>C3 Capture가 중요한 이유</h3><div class="kpis"><div class="kpi"><div class="v g">56.6%</div><div class="l">SNS 매일 이용</div><div class="s"></div></div><div class="kpi"><div class="v">1위</div><div class="l">인스타그램</div><div class="s">국내 SNS 이용</div></div></div><div class="src"><span class="ofc">공식</span> 과기정통부 2025 부가통신사업 실태조사(보도 인용)</div></div>
<div class="card"><h3>C4 Cheers: 집에서 마시는 흐름</h3><svg viewBox="0 0 340 52" width="100%" {PF}><text x="110" y="15" font-size="11" text-anchor="end" fill="{INK}">홈술을 트렌드로</text><rect x="118" y="4" width="{54.2/70*160:.0f}" height="14" fill="{M}"/><text x="{124+54.2/70*160:.0f}" y="15" font-size="11" font-weight="700" fill="{M}">54.2%</text><text x="110" y="39" font-size="11" text-anchor="end" fill="{INK}">혼술을 트렌드로</text><rect x="118" y="28" width="{52.2/70*160:.0f}" height="14" fill="{G}"/><text x="{124+52.2/70*160:.0f}" y="39" font-size="11" font-weight="700" fill="{INK}">52.2%</text></svg><div class="src"><span class="ofc">공식</span> 농식품부 · aT 2025 주류산업정보 실태조사 → C5 포장 키트로 집까지 연결</div></div>
<div class="card"><h3>상표 출원 체크리스트</h3><ul class="rl"><li>‘C5’처럼 짧은 문자 · 숫자는 식별력 약함 → 로고 결합 출원</li><li>‘C FIVE’ 영문 · ‘씨파이브’ 한글 함께 검토</li><li>욕설 연상 표현은 출원 · 공식 사용 안 함 (공서양속 조항)</li><li>43류 주점 · 음식점 서비스</li><li>29 · 30류 밀키트 · 소스 등 가공식품</li><li>35류 판매 · 온라인 쇼핑몰</li></ul><div class="src">니스 국제분류 기준 · 일반 정보이며 변리사 검토 필요</div></div>
</aside></div>
</section>
'''
a=s.index('</main>'); s=s[:a]+sec+'\n'+s[a:]
s=s.replace('<a href="#s13"><b>13</b>프랜차이즈</a>','<a href="#s13"><b>13</b>프랜차이즈</a>\n  <a href="#s14"><b>14</b>브랜드 제안</a>')
if 'figure.ph figcaption' not in s: s=s.replace('figure.ph{margin:12px 0}','figure.ph{margin:12px 0}\nfigure.ph figcaption{font-size:11.5px;color:var(--sub);margin-top:5px;line-height:1.5}',1)
open(dst,'w').write(s); print('ok', s.count('안주랩'), s.count('굽고'))
