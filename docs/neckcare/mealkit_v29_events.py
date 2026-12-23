import sys,re
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
M='#D6246E'; INK='#1B2A2F'; G='#7F8A88'; LG='#CDD3D2'; DG='#5E6866'; W_='#FAF8F5'
F='font-family="IBM Plex Sans KR, sans-serif"'
# logo symbol (pan C + 5)
SYM='<path d="M30 6 q-4 5 0 10 q4 5 0 10 M42 2 q-4 5 0 10 q4 5 0 10" fill="none" stroke="#7F8A88" stroke-width="2.6" stroke-linecap="round"/><path d="M64.6 39.6 A26 26 0 1 0 64.6 70.4" fill="none" stroke="#D6246E" stroke-width="11" stroke-linecap="round"/><line x1="15" y1="55" x2="-14" y2="55" stroke="{h}" stroke-width="8" stroke-linecap="round"/><text x="42" y="66" font-size="27" font-weight="900" fill="{h}" text-anchor="middle" font-family="Noto Sans KR, sans-serif">5</text>'
# --- poster mock: 이주의 요리사
poster=f'''<svg viewBox="0 0 300 380" width="100%" {F} role="img" aria-label="이주의 요리사 발표 게시물 예시">
<rect width="300" height="380" fill="{INK}"/>
<g transform="translate(22,14) scale(.55)">{SYM.format(h=W_)}</g>
<text x="70" y="40" font-size="13" font-weight="700" fill="{W_}" font-family="Noto Sans KR, sans-serif">C FIVE</text>
<text x="278" y="40" font-size="11" text-anchor="end" fill="{LG}">WEEK 12</text>
<text x="22" y="86" font-size="30" font-weight="900" fill="{W_}" font-family="Noto Sans KR, sans-serif">이주의 요리사</text>
<text x="22" y="106" font-size="11" fill="{M}" font-weight="700" letter-spacing="2">C5 WEEKLY CHEF</text>
<rect x="22" y="120" width="256" height="150" fill="#3A4648"/>
<circle cx="150" cy="195" r="44" fill="none" stroke="{G}" stroke-width="2"/><circle cx="150" cy="195" r="30" fill="{M}" opacity=".85"/>
<text x="150" y="258" font-size="10" text-anchor="middle" fill="{LG}">손님이 올린 요리 사진 자리</text>
<text x="22" y="296" font-size="15" font-weight="700" fill="{W_}" font-family="Noto Sans KR, sans-serif">@고대_야식요정 팀</text>
<text x="22" y="316" font-size="11.5" fill="{LG}">조합: C5 KIT 03 매콤 차돌 + KIT 07 치즈 감자</text>
<rect x="22" y="330" width="256" height="30" fill="{M}"/>
<text x="150" y="350" font-size="12" font-weight="700" text-anchor="middle" fill="#fff">이번 달 ‘손님 레시피’ 메뉴로 판매합니다</text>
</svg>'''
# --- weekly flow
steps=[('참여','키트 2개 이상\n조합해 요리'),('촬영','C3 포토 스팟\n에서 사진'),('업로드','#C5이주의요리사\n+ 조합 번호'),('선정','후보 5팀\n매장 · SNS 투표'),('보상','이용료 무료\n+ 메뉴 등재')]
fl=f'<svg viewBox="0 0 620 110" width="100%" {F}>'
for i,(a,b) in enumerate(steps):
    x=6+i*124; c=M if i in (0,4) else INK
    fl+=f'<rect x="{x}" y="10" width="108" height="84" fill="{W_ if i not in (0,4) else "#FBE9F0"}" stroke="{c}" stroke-width="1.5"/><text x="{x+54}" y="34" font-size="13" font-weight="700" text-anchor="middle" fill="{c}">{i+1}. {a}</text>'
    for k,ln in enumerate(b.split('\n')): fl+=f'<text x="{x+54}" y="{56+k*16}" font-size="11" text-anchor="middle" fill="{INK}">{ln}</text>'
    if i<4: fl+=f'<path d="M{x+110} 52 l10 0 m-4 -4 l4 4 l-4 4" stroke="{G}" stroke-width="1.6" fill="none"/>'
fl+='</svg>'
# --- semester calendar
months=['3월','4월','5월','6월','7월','8월','9월','10월','11월','12월','1월','2월']
ev=[('이주의 요리사 (매주)',0,12,M),('키트 배틀 데이 (월 1회 수요일)',0,12,DG),('동아리 · 학과 대항전',0,1.0,G),('동아리 · 학과 대항전',6,7,G),('축제 시즌 C5 완주 스탬프 2배',1.5,3,G),('축제 시즌 C5 완주 스탬프 2배',7,8,G),('방학: 동네 퇴근 키트 · 홈 C5 챌린지',4,6,DG),('방학: 동네 퇴근 키트 · 홈 C5 챌린지',10,12,DG),('연말 송년 단체 패키지',9,10,G)]
rows=[]; [rows.append(n) for n,*_ in ev if n not in rows]
L=200; cw=(620-L-6)/12; rh=24; H=len(rows)*rh+40
cal=f'<svg viewBox="0 0 620 {H}" width="100%" {F}>'
for i,mn in enumerate(months):
    x=L+i*cw; vac=mn in ('7월','8월','1월','2월')
    cal+=f'<rect x="{x:.0f}" y="18" width="{cw:.0f}" height="{len(rows)*rh}" fill="{"#F1F2F2" if vac else "#fff"}" stroke="#E3E6E6"/><text x="{x+cw/2:.0f}" y="13" font-size="10" text-anchor="middle" fill="{DG}">{mn}</text>'
for n,a,b,c in ev:
    r=rows.index(n); y=18+r*rh
    cal+=f'<rect x="{L+a*cw+2:.0f}" y="{y+6}" width="{(b-a)*cw-4:.0f}" height="12" fill="{c}"/>'
for r,n in enumerate(rows): cal+=f'<text x="{L-8}" y="{18+r*rh+16}" font-size="11" text-anchor="end" fill="{INK}" {"font-weight=\"700\"" if r==0 else ""}>{n}</text>'
cal+=f'<text x="{L}" y="{H-4}" font-size="10" fill="{DG}">회색 칸 = 방학 (학생 수요가 줄어 주민 · 직장인 · 포장 중심)</text></svg>'
# --- posts estimate
def hb(items,vmax,W=300,lw=110):
    o=f'<svg viewBox="0 0 {W} {len(items)*26+6}" width="100%" {F}>'
    for i,(l,v,c,lab) in enumerate(items):
        w=v/vmax*(W-lw-60); o+=f'<text x="{lw-6}" y="{i*26+16}" font-size="11" text-anchor="end" fill="{INK}">{l}</text><rect x="{lw}" y="{i*26+5}" width="{w:.0f}" height="15" fill="{c}"/><text x="{lw+w+5:.0f}" y="{i*26+16}" font-size="11" font-weight="700" fill="{M if c==M else INK}">{lab}</text>'
    return o+'</svg>'
posts=hb([('자연 발생',150,G,'약 150건'),('+ 이주의 요리사',100,DG,'+100'),('+ 스탬프 · 배틀',100,DG,'+100'),('합계 (목표)',350,M,'약 350건')],360)
block=f'''
  <h3 style="font-family:Noto Sans KR;font-size:17px;margin:26px 0 6px;padding-top:18px;border-top:1px solid var(--ink)">이벤트 · 고객 참여 프로그램 <span class="tag">가정</span></h3>
  <div class="msg">손님이 만든 요리가 곧 광고입니다.<br><b class="g">‘이주의 요리사’</b>를 중심으로, 만들고 · 찍고 · 올리고 · 다시 오게 하는 장치를 매주 돌립니다.</div>
  <p>C FIVE의 C3(찍고)는 손님이 스스로 홍보하는 단계입니다. 그냥 두면 일부만 사진을 올리므로, <b>올릴 이유(보상)</b>와 <b>다시 올 이유(메뉴 등재 · 스탬프)</b>를 이벤트로 만듭니다. 이벤트 비용은 대부분 원가가 낮은 테이블 이용료 면제 · 키트 증정이라 11장 마케팅 예산(월 150만 원) 안에서 운영합니다.</p>
  <h4 class="h4">대표 이벤트: 이주의 요리사 (C5 Weekly Chef)</h4>
  {fl}
  <div class="trend"><div>
  <table><tr><th style="width:90px">항목</th><th>운영 방법</th></tr>
  <tr><td class="k">참여</td><td>매장 키트 <b class="g">2개 이상을 조합</b>해 나만의 요리를 만들고, C3 포토 스팟에서 촬영. 인스타그램에 <b>#C5이주의요리사</b> + 매장 계정 태그 + 조합한 키트 번호를 적어 올림</td></tr>
  <tr><td class="k">선정</td><td>매주 일요일 마감 → 직원이 후보 5팀 선정 → 매장 QR · 인스타 스토리 투표(월~수) → 목요일 발표</td></tr>
  <tr><td class="k">보상</td><td>① 다음 방문 <b class="g">테이블 이용료 무료</b>(4인까지) ② 매장 ‘명예의 벽’ 사진 게시 ③ 우승 조합에 팀 이름을 붙여 다음 주 <b class="g">‘손님 레시피’ 메뉴</b>로 판매</td></tr>
  <tr><td class="k">월간 결선</td><td>그달 우승 4팀 중 1팀의 조합을 <b class="g">시즌 키트로 정식 출시</b>, 패키지에 이름 · 사진 등재(동의 시)</td></tr>
  <tr><td class="k">비용</td><td>주 1팀 이용료 면제 약 1.6만 원 + 월간 출시 키트 개발비. 월 10만 원 안팎 (가정)</td></tr></table>
  </div><div><h4>발표 게시물 예시</h4>{poster}<p class="note" style="margin-top:2px">SNS · 매장 모니터용 템플릿 시안. 사진 · 계정명은 예시입니다.</p></div></div>
  <h4 class="h4">함께 돌릴 이벤트</h4>
  <table><tr><th style="width:150px">이벤트</th><th>방법</th><th style="width:170px">노리는 효과</th></tr>
  <tr><td class="k">C5 완주 스탬프</td><td>한 번 방문에 C1~C5를 다 하면(사진 업로드 · 포장 구매 포함) 스탬프 1개, 5개면 시즌 키트 1개 증정</td><td>포장 구매(C5) 전환, 재방문</td></tr>
  <tr><td class="k">키트 배틀 데이</td><td>월 1회 손님이 적은 수요일, 2~4인 팀이 같은 키트 세트로 15분 요리 대결. 손님 투표로 우승팀 선정</td><td><b class="g">비수기 평일 매출</b>, 화제성</td></tr>
  <tr><td class="k">동아리 · 학과 대항전</td><td>개강 시즌(3 · 9월) 안암 1호점 인근 동아리 · 학과 단체 예약 대항전, 우승 단체에 다음 모임 이용료 면제</td><td>단체 고객 · ‘원조’ 인식(07장 보완책 ⑤)</td></tr>
  <tr><td class="k">키트 테스터단</td><td>출시 전 신메뉴 키트를 단골에게 시식 제공, 조리 시간 · 실패 여부 · 평점 기록</td><td>키트 R&amp;D 데이터(07장 보완책 ①)</td></tr>
  <tr><td class="k">홈 C5 챌린지</td><td>포장 키트로 집에서 만든 사진을 올리면 다음 매장 방문 사이드 1개 증정</td><td>매장 밖 매출 · 방학 공백 보완</td></tr>
  <tr><td class="k">생일 · 기념일 키트</td><td>멤버십 생일 달에 ‘생일 키트’ 할인, 케이크 대신 함께 만드는 안주</td><td>멤버십 가입 · 소모임 방문</td></tr></table>
  <h4 class="h4">학기 캘린더 (안암 1호점 기준)</h4>{cal}
  <div class="box"><b>운영 원칙 · 주의할 점</b><ul style="margin-top:4px">
    <li><b class="g">보상은 술이 아니라 이용료 · 키트 · 메뉴 등재로</b> 줍니다. 주류 무료 제공이나 과음을 부추기는 표현은 쓰지 않습니다(국민건강증진법의 주류 광고 기준 확인 필요).</li>
    <li>참여는 <b>성인 확인 후</b>에만 받고, 대학가라도 미성년자가 섞이지 않게 합니다.</li>
    <li>손님 사진을 메뉴판 · 패키지 · 광고에 쓸 때는 <b>사용 동의</b>를 따로 받고, 개인정보는 연락용 계정 정도만 받습니다.</li>
    <li>투표는 매장 · 계정 단위 1인 1표로 하고, 선정 기준(맛 표현 · 사진 · 조합 아이디어)을 미리 공개해 공정성 논란을 막습니다.</li>
    <li>이벤트 성과는 14장 목표의 ‘해시태그 게시물 월 300~500건’과 ‘3개월 재방문율 40%’로 매달 점검합니다.</li>
  </ul></div>'''
a=s.index('<section id="s9">'); r=s.index('</div><aside class="rail">',a); s=s[:r]+block+s[r:]
card=f'''<div class="card"><h3>SNS 게시물 월 추정 (1호점)</h3>{posts}<div class="src"><span class="tag">가정</span> 하루 손님 60명 · 20테이블 중 약 30%가 자연 업로드 → 월 약 150건. 이벤트로 14장 목표(월 300~500건) 달성</div></div><div class="card"><h3>이주의 요리사 목표</h3><div class="kpis"><div class="kpi"><div class="v g">주 30팀</div><div class="l">참여 팀</div><div class="s">해시태그 기준</div></div><div class="kpi"><div class="v">월 4종</div><div class="l">손님 레시피</div><div class="s">메뉴 등재</div></div></div><div class="src"><span class="tag">가정</span> 기획 목표치</div></div>'''
a=s.index('<section id="s9">'); r=s.index('</aside>',a); s=s[:r]+card+s[r:]
s=s.replace('<a href="#s9"><b>09</b>론칭 방법</a>','<a href="#s9"><b>09</b>론칭 · 이벤트</a>')
s=s.replace('<h2>최초 론칭 방법</h2><span class="en">LAUNCH PLAN</span>','<h2>최초 론칭 · 이벤트</h2><span class="en">LAUNCH &amp; EVENTS</span>')
s=s.replace('기획서 v2.8 ·','기획서 v2.9 ·')
open(dst,'w').write(s); print('ok')
