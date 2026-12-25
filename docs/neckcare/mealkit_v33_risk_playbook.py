import sys
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
M='#D6246E'; INK='#1B2A2F'; G='#7F8A88'; LG='#CDD3D2'; DG='#5E6866'; FOG='#E3E6E6'
F='font-family="IBM Plex Sans KR, sans-serif"'
# ---------- risk matrix
risks=[(1,'수요 부족',3,5),(2,'방학 공백',5,3),(3,'모방 경쟁',4,3),(4,'키트 원가↑',3,3),(5,'임대료 · 재계약',3,4),(6,'인력 이탈 · 과부하',3,3),
       (7,'식품 · 화상 사고',2,5),(8,'청소년 주류 · 인허가',2,5),(9,'SNS 반응 부족',3,3),(10,'이용료 거부감',3,3),(11,'상표 거절',3,2),(12,'투자자 분쟁',2,4)]
W,H,L,T=440,330,46,14; cw=(W-L-10)/5; ch=(H-T-46)/5
o=f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:520px" {F}>'
for i in range(5):
    for j in range(5):
        sc=(i+1)*(j+1); fill=M if sc>=15 else ('#F3C6D7' if sc>=9 else '#F1F2F2')
        op='0.22' if sc>=15 else '1'
        o+=f'<rect x="{L+i*cw}" y="{T+(4-j)*ch}" width="{cw-2}" height="{ch-2}" fill="{fill}" fill-opacity="{op}"/>'
for k in range(5):
    o+=f'<text x="{L+k*cw+cw/2}" y="{H-30}" font-size="10" text-anchor="middle" fill="{DG}">{k+1}</text>'
    o+=f'<text x="{L-8}" y="{T+(4-k)*ch+ch/2+3}" font-size="10" text-anchor="end" fill="{DG}">{k+1}</text>'
o+=f'<text x="{L+(W-L)/2}" y="{H-10}" font-size="11" text-anchor="middle" fill="{INK}">발생 가능성 →</text>'
o+=f'<text x="14" y="{T+(H-T-46)/2}" font-size="11" text-anchor="middle" fill="{INK}" transform="rotate(-90 14 {T+(H-T-46)/2})">영향 크기 →</text>'
cnt={}
for n,nm,l,i in risks:
    key=(l,i); k=cnt.get(key,0); cnt[key]=k+1
    cx=L+(l-1)*cw+16+k*24; cy=T+(5-i)*ch+18+(k//3)*0
    if k>=3: cx=L+(l-1)*cw+16+(k-3)*24; cy+=26
    hot=l*i>=15
    o+=f'<circle cx="{cx}" cy="{cy}" r="10" fill="{M if hot else INK}"/><text x="{cx}" y="{cy+3.5}" font-size="10" font-weight="700" text-anchor="middle" fill="#fff">{n}</text>'
o+='</svg>'
mat=o
leg=' · '.join(f'<b>{n}</b> {nm}' for n,nm,l,i in risks)
# ---------- risk table
rows=[
('1','수요 부족','하루 손님 44명 미만이 4주 지속','손익분기(42~44명) 아래에서 월 적자','평일 이벤트(배틀 데이) · 단체 예약 영업 · 메뉴 3종 교체','2개월 연속 40명 미만 → 플랜 B 전환, 3개월 → 양도 검토'),
('2','방학 매출 공백','7~8월 · 1~2월 매출 −30% 이상','대학가 1호점의 계절 적자','주민 · 직장인용 퇴근 키트, 포장 · 홈 C5 챌린지, 대관','방학 2개월 단축 영업(주 5일), 파트타임 시간 축소'),
('3','모방 경쟁','반경 500m 내 유사 업태 오픈','가격 경쟁 · 손님 분산','멤버십 · 손님 레시피 · 시즌 키트로 차별(07장 보완책)','가격 인하 대신 이용료 무료 데이 한정 운영'),
('4','키트 원가 상승','키트 원가율 40% 초과','이익률 3~4%p 하락','공급처 2곳 이상, 레시피 재설계, 시즌 메뉴 교체','키트 가격 500~1,000원 인상 (메뉴판 사전 고지)'),
('5','임대료 · 재계약','재계약 6개월 전 인상 통보','임대료 +50%면 월 이익 약 225만 감소','계약 시 5년 이상 · 인상 상한(상가임대차법 5%) 확인','이전 · 2호점 상권으로 재배치, 시설 이전 가능 설계'),
('6','인력 이탈 · 과부하','주 52시간 초과 · 퇴사 발생','2인 운영 붕괴 → 서비스 저하','파트타임 풀 3명 확보, 업무 매뉴얼 · 식기세척기','매니저 공백 시 대표 직접 운영 + 영업시간 단축'),
('7','식품 · 화상 사고','알레르기 · 화상 접수 1건','영업정지 · SNS 악평','알레르기 표시, 인덕션 · 자동 차단, 조리 카드 안전 문구','영업배상책임보험 처리, 공개 사과 · 재발 방지 공지'),
('8','청소년 주류 · 인허가','신분증 미확인 적발','영업정지 · 과징금','입장 시 전원 신분증 확인, QR 주문 성인 인증','행정처분 대응 · 직원 재교육, 노무 · 법률 자문'),
('9','SNS 반응 부족','월 해시태그 게시물 150건 미만','무료 홍보 효과 소멸','포토 스팟 개선, 이주의 요리사 보상 강화, 동아리 제휴','소규모 유료 광고(월 50~100만) 3개월 시험'),
('10','이용료 거부감','리뷰에 이용료 불만 10% 이상','객수 −5% 이상','이용료 포함 혜택(소스바 · 웰컴 안주) 강조','A 모델(이용료 없음)로 복귀 — 11장 비교 기준'),
('11','상표 거절','KIPRIS 유사 상표 발견','간판 · 패키지 교체 비용','오픈 전 출원 · 변리사 검토, 로고 결합 출원','2순위 이름(만들술 등)으로 오픈 전 교체'),
('12','투자자 분쟁','배분 · 운영 이견, 추가 출자 요구','의사결정 지연 · 자금 경색','계약서에 배분 · 정보 공개 · 탈퇴 · 손실 분담 명시','지분 매입 조항(가격 산정 방식 미리 합의)'),
]
tb='<table style="font-size:12.5px"><tr><th style="width:26px">#</th><th style="width:96px">리스크</th><th>조기 경보 (트리거)</th><th>예상 시나리오</th><th>1차 대응 (미리 · 즉시)</th><th>최악 시 대응</th></tr>'
for n,nm,tr,sc,a1,a2 in rows:
    hot=n in ('1','7','8')
    tb+=f'<tr><td class="k" style="color:{M if hot else INK}">{n}</td><td class="k">{nm}</td><td>{tr}</td><td>{sc}</td><td>{a1}</td><td>{a2}</td></tr>'
tb+='</table>'
# ---------- 3 scenarios at 6 months
def sc_card(title,cond,col,txt,num,acts):
    li=''.join(f'<li>{a}</li>' for a in acts)
    return f'''<div style="border-top:4px solid {col};background:#F1F2F2;padding:12px 14px">
<div style="font-size:11px;color:{DG}">{cond}</div><div style="font-family:Noto Sans KR;font-weight:900;font-size:17px;color:{col if col!=LG else INK}">{title}</div>
<div style="font-size:12px;margin:2px 0 6px">{txt}</div><div style="font-size:20px;font-weight:700;color:{col if col!=LG else INK}">{num}</div>
<ul style="font-size:12px;margin:6px 0 0;padding-left:16px">{li}</ul></div>'''
cards=f'''<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:8px 0 14px">
{sc_card('순항','하루 손님 52명 이상',M,'손익분기를 넉넉히 넘김','월 영업이익 약 +310만 원 이상',['2호점 상권 조사 착수 (건대입구)','키트 공급 일원화 · 원가 협상','투자자 배분 시작'])}
{sc_card('정체','하루 손님 44~51명',DG,'겨우 손익분기 근처','월 영업이익 약 0~+280만 원',['메뉴 3종 교체, 평일 이벤트 강화','이용료 모델 A/B 요일 시험','확장 보류, 예비비 지키기'])}
{sc_card('위기','하루 손님 44명 미만',INK,'40명이면 월 −130만, 35명이면 −320만 원 (A)','예비비 소진 경고',['2개월 연속 → 플랜 B 전환','3개월 연속 → 양도 · 철수 절차','추가 출자 없이 손실 상한 지킴'])}
</div>'''
# ---------- gate diagram
gates=[('0','준비','M−4~M−2','키트 원가율 ≤38% · 조리 ≤10분','원가 · 조리 시간 기준 미달','약 500'),
       ('1','팝업','M−2 · 2~4주','조리 만족 · SNS 게시 · 포장 구매 3가지 확인','3가지 중 2개 이상 미달 → 계약하지 않음','약 1,000'),
       ('2','점포 계약','M−2~M−1','상권 실사 통과 · 임대 조건 · 배기 확인','임대료가 가정보다 30% 이상 높음','약 6,000+'),
       ('3','오픈 3개월','M+1~M+3','하루 손님 40명 이상 추세','30명 미만 지속 → 메뉴 · 가격 긴급 수정','18,500'),
       ('4','6개월 점검','M+6','하루 손님 44명 이상(손익분기)','40명 미만 2개월 연속 → 플랜 B','+운영 적자'),
       ('5','12개월 판단','M+12','손익분기 안정 · 재방문 40%','미달 시 확장 없음, 양도 검토','—')]
gw=150; gx=f'<svg viewBox="0 0 {len(gates)*gw} 130" width="100%" {F}>'
for i,(n,nm,t,go,st,inv) in enumerate(gates):
    x=i*gw+6; big=n=='2'
    gx+=f'<rect x="{x}" y="10" width="{gw-18}" height="58" rx="4" fill="{M if big else INK}"/>'
    gx+=f'<text x="{x+10}" y="30" font-size="10" fill="#fff" opacity=".8">GATE {n} · {t}</text><text x="{x+10}" y="52" font-size="15" font-weight="700" fill="#fff">{nm}</text>'
    if i<len(gates)-1: gx+=f'<path d="M{x+gw-14} 39 h10 m-5 -5 l5 5 l-5 5" stroke="{DG}" stroke-width="2" fill="none"/>'
    gx+=f'<text x="{x+4}" y="88" font-size="10" fill="{DG}">누적 투입 (만 원)</text><text x="{x+4}" y="108" font-size="15" font-weight="700" fill="{M if big else INK}">{inv}</text>'
gx+=f'<text x="{6}" y="126" font-size="10" fill="{M}">▲ 가장 큰 결정은 GATE 2(점포 계약) — 이 전에 멈추면 잃는 돈은 1,000만 원 안팎입니다.</text></svg>'
gtb='<table style="font-size:12.5px"><tr><th style="width:110px">게이트</th><th>통과 기준 (Go)</th><th>멈춤 · 수정 기준 (Stop)</th></tr>'+''.join(f'<tr><td class="k">{n}. {nm}</td><td>{go}</td><td>{st}</td></tr>' for n,nm,t,go,st,inv in gates)+'</table>'
# ---------- loss comparison bars
loss=[('준비 단계 중단',500,G),('계약 전 중단',1000,G),('6개월 철수 (기본)',10100,INK),('6개월 철수 (절감책 적용)',7300,M)]
bw=520; lb=f'<svg viewBox="0 0 {bw} 160" width="100%" style="max-width:600px" {F}>'
mx=11000; lw=150
for i,(nm,v,c) in enumerate(loss):
    y=10+i*36; w=(bw-lw-70)*v/mx
    lb+=f'<text x="{lw-8}" y="{y+17}" font-size="11.5" text-anchor="end" fill="{INK}">{nm}</text><rect x="{lw}" y="{y+4}" width="{w}" height="20" fill="{c}"/><text x="{lw+w+6}" y="{y+19}" font-size="12" font-weight="700" fill="{c}">{v:,}만</text>'
lb+='</svg>'
# waterfall for 6-month exit
wf=[('시설 · 개업비 미회수',8000),('원상복구비',1000),('운영 현금 적자 6개월',1100)]
ww=520; wsvg=f'<svg viewBox="0 0 {ww} 190" width="100%" style="max-width:600px" {F}>'
sc=150/10500; x=20; acc=0
for nm,v in wf:
    h=v*sc; y=165-(acc+v)*sc
    wsvg+=f'<rect x="{x}" y="{y}" width="90" height="{h}" fill="{INK}"/><text x="{x+45}" y="{y-5}" font-size="11.5" font-weight="700" text-anchor="middle" fill="{INK}">{v:,}</text><text x="{x+45}" y="182" font-size="10" text-anchor="middle" fill="{DG}">{nm}</text>'
    acc+=v; x+=118
h=acc*sc; wsvg+=f'<rect x="{x}" y="{165-h}" width="90" height="{h}" fill="{M}"/><text x="{x+45}" y="{165-h-5}" font-size="12" font-weight="700" text-anchor="middle" fill="{M}">{acc:,}</text><text x="{x+45}" y="182" font-size="10" text-anchor="middle" fill="{M}">총 손실 (투자의 55%)</text>'
wsvg+='</svg>'
dash='''<table style="font-size:12.5px"><tr><th>주간 지표</th><th>정상</th><th>주의</th><th style="color:#D6246E">위험 (즉시 대응)</th></tr>
<tr><td class="k">하루 평균 손님</td><td>52명 이상</td><td>44~51명</td><td>44명 미만</td></tr>
<tr><td class="k">키트 원가율</td><td>38% 이하</td><td>38~40%</td><td>40% 초과</td></tr>
<tr><td class="k">포장 키트 비중</td><td>15% 이상</td><td>10~15%</td><td>10% 미만</td></tr>
<tr><td class="k">3개월 재방문율</td><td>40% 이상</td><td>30~40%</td><td>30% 미만</td></tr>
<tr><td class="k">#C5 게시물 (월)</td><td>300건 이상</td><td>150~300건</td><td>150건 미만</td></tr>
<tr><td class="k">조리 실패 · 불만 문의</td><td>5% 미만</td><td>5~10%</td><td>10% 이상</td></tr>
<tr><td class="k">예비비 잔액</td><td>2,000만 이상</td><td>1,000~2,000만</td><td>1,000만 미만</td></tr></table>'''
planb='''<table style="font-size:12.5px"><tr><th style="width:150px">플랜 B 전환안</th><th>내용</th><th style="width:170px">추가 비용 · 효과 (가정)</th></tr>
<tr><td class="k">① 낮 영업 추가</td><td>점심 ‘1인 키트 정식’(밥 · 국 포함) — 같은 설비로 회전 추가</td><td>파트타임 시간만 추가, 하루 +15~20명 목표</td></tr>
<tr><td class="k">② 키트 숍 중심 전환</td><td>좌석 일부를 줄이고 포장 · 온라인 키트 판매 비중 확대</td><td>인건비 절감, 주류 매출은 감소</td></tr>
<tr><td class="k">③ 대관 · 파티룸</td><td>동아리 · 생일 · 회식 단체 대관을 주말 저녁 주력으로</td><td>예약제로 인력 예측 가능</td></tr>
<tr><td class="k">④ 공간 공유</td><td>낮 시간 쿠킹 클래스 · 공유주방 임대</td><td>임대 수입으로 고정비 일부 상쇄</td></tr>
<tr><td class="k">⑤ 양도 · 철수</td><td>배기 · 조리 설비를 살린 ‘시설 권리금’ 양도</td><td>손실 상한을 지키는 마지막 선택</td></tr></table>'''
pm='''<table style="font-size:12.5px"><tr><th style="width:200px">“2년 뒤 실패했다면, 이유는?”</th><th>지금 미리 할 일</th></tr>
<tr><td class="k">신기해서 한 번 오고 끝났다</td><td>시즌 키트 · 손님 레시피로 매달 새 메뉴, 멤버십 · 스탬프로 재방문 설계</td></tr>
<tr><td class="k">조리가 귀찮았다</td><td>팝업에서 조리 시간 · 만족도 측정, 10분 넘는 키트는 출시하지 않음</td></tr>
<tr><td class="k">방학에 버티지 못했다</td><td>예비비 3,000만 원을 방학 2회분으로 배정, 주민 · 직장인 키트 미리 준비</td></tr>
<tr><td class="k">대표가 지쳐 쓰러졌다</td><td>2인 + 파트타임 체계와 매뉴얼, 주 1회 휴무 원칙</td></tr>
<tr><td class="k">너무 빨리 2호점을 냈다</td><td>12개월 게이트 통과 전에는 확장 금지 (13장 원칙과 연결)</td></tr></table>'''
legal='''<ul class="pts">
<li><strong>보험</strong>영업배상책임보험(화상 · 식중독), 화재보험, 시설 · 가스 배상책임 — 오픈 전 가입</li>
<li><strong>안전</strong>인덕션 과열 자동 차단, 테이블별 소화기 위치 표시, 가스 · 전기 정기 점검</li>
<li><strong>주류 · 청소년</strong>입장 시 전원 신분증 확인, QR 주문 성인 인증, 직원 교육 기록 보관</li>
<li><strong>식품 표시</strong>키트별 원산지 · 알레르기 · 제조일 · 소비기한 표시 (포장 판매 영업 신고 유형 확인)</li>
<li><strong>임대차</strong>계약 기간 · 갱신 · 인상 상한 · 원상복구 범위 · 권리금 회수 기회 조항 확인</li>
<li><strong>투자 계약</strong>배분 순서 · 회계 공개 주기 · 탈퇴 · 지분 매입 · 손실 분담 · 추가 출자 의무 없음 명시 (변호사 검토)</li>
</ul>'''
part='<div class="part"><span>PART 7</span>어떻게 실패를 줄이나</div>'
sec15=f'''
<section id="s15">
  <div class="sh"><span class="no">15</span><h2>리스크별 예상 시나리오 · 대응</h2><span class="en">RISK PLAYBOOK</span></div>
<div class="sbody"><div class="sc">
  <div class="msg">리스크마다 <b class="g">‘무엇을 보면 위험 신호인지(트리거)’</b>와 <b class="g">‘그때 무엇을 할지’</b>를 미리 정해 둡니다.<br>위기가 왔을 때 고민하지 않고, 정해 둔 순서대로 움직이기 위해서입니다.</div>
  <p>12가지 리스크를 발생 가능성과 영향 크기로 매겼습니다(1~5점, 기획 단계의 정성 평가). 오른쪽 위 마젠타 구역이 가장 먼저 대비할 리스크입니다.</p>
  <h4 class="h4">리스크 지도</h4>
  {mat}
  <p class="note">{leg}</p>
  <div class="box"><b>가장 먼저 대비할 3가지</b> ① <b class="g">수요 부족</b> — 실패의 가장 큰 원인, 팝업 검증과 손실 상한으로 대비 · ⑦ <b class="g">식품 · 화상 사고</b>와 ⑧ <b class="g">청소년 주류</b> — 자주 일어나지는 않지만 한 번에 영업정지 · 평판 타격, 오픈 전에 막아야 합니다.</div>
  <h4 class="h4">리스크별 트리거 · 시나리오 · 대응표</h4>
  {tb}
  <h4 class="h4">오픈 6개월 차 — 3가지 시나리오별 행동 계획</h4>
  <p>6개월 차 하루 평균 손님 수로 상황을 세 갈래로 나누고, 갈래마다 할 일을 미리 정했습니다(수익은 11장 A 모델 · 인건비 월 860만 원 기준 추정).</p>
  {cards}
  <p class="note">손님 수 · 이익은 11장 수익성 모델에서 계산한 가정치입니다. 실제 판단은 아래 16장의 주간 지표로 합니다.</p>
</div><aside class="rail"><div class="rt">근거 데이터</div>
<div class="card"><h3>손익분기와 위기선</h3><div class="kpis"><div class="kpi"><div class="v g">42~44명</div><div class="l">하루 손익분기</div><div class="s">11장, 이용료 · 기본 모델</div></div><div class="kpi"><div class="v">−130만</div><div class="l">40명일 때 월 영업이익</div><div class="s">A 모델</div></div><div class="kpi"><div class="v">−320만</div><div class="l">35명일 때</div><div class="s">A 모델</div></div><div class="kpi"><div class="v">3,000만</div><div class="l">운영 예비비</div><div class="s">10장</div></div></div><div class="src"><span class="tag">가정</span> 기획서 수익성 모델</div></div>
<div class="card"><h3>상권별 주점 폐업률 (연간)</h3><ul class="rl"><li>안암 · 고려대 9.2% (1순위, 후보 중 최저)</li><li>건대입구 22.5%</li><li>홍대 메인 약 30%</li></ul><div class="src"><span class="ofc">공식</span> 서울시 상권분석서비스 2025 (08장 분석)</div></div>
<div class="card"><h3>외식업 수익성</h3><ul class="rl"><li>영업이익률 12% → 8.7%</li><li>작은 충격에도 적자로 돌아서는 구조</li></ul><div class="src"><span class="prs">보도</span> 농식품부 외식업체 경영실태조사 인용</div></div>
</aside></div>
</section>
<section id="s16">
  <div class="sh"><span class="no">16</span><h2>실패 비용을 줄이는 장치</h2><span class="en">FAIL-SAFE DESIGN</span></div>
<div class="sbody"><div class="sc">
  <div class="msg">실패를 0으로 만들 수는 없습니다. 대신 <b class="g">작게 시험하고, 멈출 기준을 미리 정하고, 잃을 수 있는 돈의 상한</b>을 정합니다.<br>점포 계약 전에 멈추면 손실은 약 1,000만 원, 오픈 6개월 뒤 철수하면 약 1억 원입니다.</div>
  <h4 class="h4">① 단계별 Go / Stop 게이트</h4>
  {gx}
  {gtb}
  <h4 class="h4">② 멈추는 시점에 따라 달라지는 손실</h4>
  <div class="trend"><div>{lb}<p class="note">팝업 비용 500만 원(09장)과 키트 개발비 약 500만 원을 더한 값이 ‘계약 전 중단’ 손실입니다.</p></div>
  <div>{wsvg}<p class="note">6개월 철수(하루 35명 가정): 시설 · 개업비 1억 500만 원 중 중고 설비 · 시설 권리금으로 약 2,500만 원 회수, 보증금 5,000만 원에서 원상복구비 약 1,000만 원 차감.</p></div></div>
  <div class="box"><b>손실을 줄이는 3가지</b> ① 배기 설비가 남은 <b class="g">고깃집 · 주점 폐점 매장 인수</b>(조리 · 배기 1,800만 원 중 상당 부분 절감) ② 쇼케이스 · 냉장 설비는 <b class="g">중고 · 렌탈</b> ③ 인테리어는 이동 가능한 가구 · 사인물 중심으로 — 철수 시 2호점 · 양도에 재활용. 적용 시 6개월 철수 손실 약 1억 100만 → <b class="g">약 7,300만 원</b>(가정).</div>
  <h4 class="h4">③ 손실 상한 (Stop-Loss) 규칙</h4>
  <ul class="pts">
    <li><strong>예비비 규칙</strong>운영 예비비 3,000만 원 중 2,000만 원을 쓰면 플랜 B 전환 회의, 2,500만 원이면 양도 · 철수 절차 시작</li>
    <li><strong>손님 수 규칙</strong>하루 평균 40명 미만 2개월 연속 → 플랜 B, 3개월 연속 → 양도 · 철수</li>
    <li><strong>추가 출자 없음</strong>손실을 메우려고 추가 출자를 받지 않습니다 — 손실이 처음 투자 범위를 넘지 않게 합니다</li>
    <li><strong>결정 방식</strong>규칙에 걸리면 대표 · 투자자 회의를 2주 안에 열고, 결과를 기록으로 남깁니다</li>
  </ul>
  <h4 class="h4">④ 플랜 B — 문 닫기 전에 시도할 전환안</h4>
  {planb}
  <h4 class="h4">⑤ 주간 조기 경보 대시보드</h4>
  <p>매주 월요일 7개 지표를 확인합니다. ‘위험’ 칸에 2개 이상 걸리면 15장 대응표의 1차 대응을 바로 시작합니다.</p>
  {dash}
  <h4 class="h4">⑥ 사전 부검 — 실패를 먼저 상상하기</h4>
  {pm}
  <h4 class="h4">⑦ 보험 · 안전 · 법무 체크리스트 (오픈 전)</h4>
  {legal}
  <p class="note">금액 · 기준치는 모두 기획 단계의 가정입니다. 보험 상품 · 계약 조항 · 영업 신고 유형은 보험사 · 변호사 · 관할 지자체 확인이 필요합니다.</p>
</div><aside class="rail"><div class="rt">근거 데이터</div>
<div class="card"><h3>손실 비교 (만 원, 가정)</h3><div class="kpis"><div class="kpi"><div class="v">500~1,000</div><div class="l">준비 · 계약 전 중단</div></div><div class="kpi"><div class="v g">7,300</div><div class="l">6개월 철수 (절감책)</div></div><div class="kpi"><div class="v">10,100</div><div class="l">6개월 철수 (기본)</div></div><div class="kpi"><div class="v">18,500</div><div class="l">총 소요 자금</div></div></div><div class="src"><span class="tag">가정</span> 10 · 11장 수치로 계산</div></div>
<div class="card"><h3>팝업 = 가장 싼 보험</h3><ul class="rl"><li>팝업 비용 약 500만 원(09장)</li><li>계약 후 실패 손실의 약 1/10</li><li>조리 · 사진 · 포장 3가지를 돈 쓰기 전에 확인</li></ul><div class="src"><span class="tag">가정</span> 09장 론칭 계획</div></div>
<div class="card"><h3>임대차 보호 확인</h3><ul class="rl"><li>차임 증액 상한 5%</li><li>계약갱신요구권 최대 10년</li><li>권리금 회수 기회 보호</li></ul><div class="src"><span class="ofc">공식</span> 상가건물 임대차보호법 (환산보증금 기준 적용 범위 확인 필요)</div></div>
</aside></div>
</section>
'''
i=s.index('<div class="part"><span>APPENDIX</span>')
s=s[:i]+part+sec15+s[i:]
a='<div class="pt"><b>APPENDIX</b> 부록</div>'; assert a in s
s=s.replace(a,'<div class="pt"><b>PART 7</b> 어떻게 실패를 줄이나</div>\n  <a href="#s15"><b>15</b>리스크 시나리오 · 대응</a>\n  <a href="#s16"><b>16</b>실패 비용 줄이기</a>\n  '+a,1)
link='<a href="https://www.law.go.kr/법령/상가건물임대차보호법">상가건물 임대차보호법(국가법령정보센터)</a>'
s=s.replace('<footer>\n  <b>출처</b> · ','<footer>\n  <b>출처</b> · '+link+' · ',1)
assert '기획서 v3.2 ·' in s
s=s.replace('기획서 v3.2 ·','기획서 v3.3 ·')
open(dst,'w').write(s); print('ok')
