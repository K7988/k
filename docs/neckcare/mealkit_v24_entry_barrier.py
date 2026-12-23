import sys
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
M='#D6246E'; INK='#1B2A2F'; G='#7F8A88'; LG='#CDD3D2'; DG='#5E6866'
F='font-family="IBM Plex Sans KR, sans-serif"'
# moat ladder chart
items=[('인테리어 · 포토 스팟',1),('셀프 조리 메뉴 구성',1.5),('C1~C5 동선 · 브랜드',2.5),('키트 레시피 · 표준화',3.5),('중앙 공급망 · 원가',4),('고객 데이터 · 멤버십',4),('키트 유통 채널 (매장 밖)',4.5)]
W=620; lw=170; span=W-lw-90
o=f'<svg viewBox="0 0 {W} {len(items)*28+30}" width="100%" style="max-width:660px" {F}>'
for v in range(1,6):
    x=lw+v/5*span; o+=f'<line x1="{x:.0f}" y1="0" x2="{x:.0f}" y2="{len(items)*28}" stroke="#EEE"/><text x="{x:.0f}" y="{len(items)*28+14}" font-size="9.5" text-anchor="middle" fill="{DG}">{v}</text>'
for k,(n,v) in enumerate(items):
    y=k*28; c=M if v>=3.5 else G; bw=v/5*span
    o+=f'<text x="{lw-8}" y="{y+18}" font-size="11.5" text-anchor="end" fill="{INK}">{n}</text><rect x="{lw}" y="{y+6}" width="{bw:.0f}" height="16" fill="{c}"/><text x="{lw+bw+6:.0f}" y="{y+18}" font-size="10.5" font-weight="700" fill="{M if v>=3.5 else INK}">{"쉽게 따라함" if v<2 else ("따라하기 보통" if v<3.5 else "따라하기 어려움")}</text>'
o+=f'<text x="{lw+span/2:.0f}" y="{len(items)*28+28}" font-size="10" text-anchor="middle" fill="{DG}">모방 난이도 (1 쉬움 ~ 5 어려움, 정성 평가)</text></svg>'
ladder=o
sec=f'''
  <h4 class="h4">진입장벽이 낮다는 약점과 보완책</h4>
  <div class="msg" style="font-size:15px">매장 형태는 6개월이면 누구나 따라 합니다.<br>그래서 <b class="g">따라 하기 어려운 것을 매장 뒤에 쌓는 것</b>이 경쟁 전략의 핵심입니다.</div>
  <p>밀키트를 골라 직접 요리하는 술집이라는 <b>업태 자체는 특허나 상표로 막을 수 없습니다</b>. 인테리어, 셀프 조리 테이블, 포토 스팟은 기존 이자카야나 정육식당, 대형 프랜차이즈가 금방 베낄 수 있습니다. 실제로 국내 음식업은 창업이 줄고 있지만(2025년 신규 −13.6%), 잘되는 형태가 보이면 비슷한 가게는 빠르게 늘어납니다. 따라서 겉모습이 아니라 <b>키트 · 공급망 · 데이터 · 매장 밖 판매</b>처럼 시간이 쌓여야 생기는 것에서 차이를 만듭니다.</p>
  {ladder}
  <h4 class="h4">보완책 6가지</h4>
  <table><tr><th style="width:150px">보완책</th><th>무엇을 하나</th><th>왜 따라 하기 어려운가</th><th style="width:90px">시점</th></tr>
  <tr><td><b class="g">① 키트 R&amp;D · 표준화</b></td><td>레시피별 조리 시간 · 실패율을 기록해 ‘10분 · 3단계 · 실패 5% 미만’ 기준을 통과한 키트만 출시. 시즌 키트 월 1~2종 교체</td><td>레시피는 베껴도 실패율 데이터와 교체 속도는 시간이 쌓여야 생김. 소스 배합은 영업비밀로 관리</td><td>팝업부터</td></tr>
  <tr><td><b class="g">② 중앙 공급망 · 원가</b></td><td>키트를 OEM · 중앙 주방에서 일괄 생산하고, 매장이 늘수록 매입 단가를 낮춤. 폐기율을 매장별로 관리</td><td>매장 1~2곳짜리 모방 가게는 같은 원가를 낼 수 없음. 점포 수가 곧 원가 경쟁력</td><td>직영 2~3호점</td></tr>
  <tr><td><b class="g">③ 매장 밖 매출 (C5)</b></td><td>매장에서 먹어 본 키트를 포장 · 온라인 · 편의점 · B2B(다른 주점 납품)로 판매</td><td>모방 매장은 매장 매출뿐. 우리는 ‘키트 브랜드’라 매장이 광고판이자 유통 거점이 됨</td><td>12개월 이후</td></tr>
  <tr><td><b class="g">④ 고객 데이터 · 멤버십</b></td><td>QR 주문 · POS로 인기 키트, 재방문, 포장 구매를 추적. C5 완주 스탬프 · 멤버십 · 생일 키트</td><td>데이터는 운영 기간만큼만 쌓임. 스탬프 · 멤버십은 단골이 다른 가게로 옮기기 아깝게 만듦</td><td>1호점 오픈</td></tr>
  <tr><td><b class="g">⑤ 브랜드 · 커뮤니티</b></td><td>손님 사진 아카이브(#C5), 대학 동아리 · 학생회 제휴, ‘이달의 베스트 요리’ 시상</td><td>사진과 이야기는 그 브랜드에만 쌓임. 대학가에서 ‘원조’ 인식이 생기면 후발 주자가 넘기 어려움</td><td>팝업부터</td></tr>
  <tr><td><b class="g">⑥ 권리 확보 · 입지 선점</b></td><td>상표(문자 + 로고), 키트 패키지 · 조리 카드 디자인 등록 검토, 대학가 핵심 1층 먼저 확보, 직영 3곳을 같은 권역에 묶어 출점</td><td>업태는 못 막아도 이름 · 디자인은 지킬 수 있음. 좋은 자리는 한 번 잡으면 경쟁자가 못 씀</td><td>팝업 전후</td></tr></table>
  <h4 class="h4">모방 시나리오별 대응</h4>
  <table><tr><th style="width:190px">누가 따라 하면</th><th>예상되는 모습</th><th>우리 대응</th></tr>
  <tr><td>근처 이자카야 · 포차</td><td>셀프 조리 메뉴 몇 가지를 추가</td><td>메뉴 수가 아니라 ‘실패 없는 10분 키트’와 포장 판매로 차별. 같은 키트를 집에서 다시 살 수 있다는 점 강조</td></tr>
  <tr><td>정육식당 · 고깃집</td><td>상차림비 구조에 키트 · 주류 강화</td><td>고기 중심 vs 다양한 안주 키트 · 시즌 교체. 2030 · 소모임 · 사진 경험으로 타깃 분리</td></tr>
  <tr><td>대형 외식 프랜차이즈</td><td>자본으로 빠르게 다점포 출점</td><td>먼저 대학가 ‘원조’ 인식 확보. 직영 3곳의 운영 데이터와 키트 유통으로 다른 수익 구조 유지. 필요하면 B2B 키트 공급자로 협력</td></tr>
  <tr><td>밀키트 회사</td><td>체험 매장 · 팝업 오픈</td><td>밀키트 회사는 술집 운영 경험이 없음. 주류 페어링 · 테이블 경험 · 상권 운영 노하우로 대응</td></tr></table>
  <div class="box"><b>정리</b> 진입장벽은 처음부터 있는 게 아니라 <b class="g">쌓는 것</b>입니다. 0~6개월은 레시피와 브랜드, 6~18개월은 공급망 · 데이터 · 멤버십, 18개월 이후에는 키트 유통과 가맹으로 장벽을 높입니다. 이 순서는 13장 프랜차이즈 로드맵과 같습니다.</div>
'''
a=s.index('<section id="s7">'); r=s.index('</div><aside class="rail">',a)
s=s[:r]+sec+s[r:]
card=f'''<div class="card"><h3>왜 ‘쌓는 장벽’이 필요한가</h3><ul class="rl"><li>업태 · 인테리어는 특허 · 상표 보호 대상이 아님</li><li>무인 밀키트 매장 비중 12% → 2%: 진열만 따라 한 가게는 버티지 못함</li><li>점포 수가 늘수록 키트 원가가 내려가는 구조 = 규모의 경제</li></ul><div class="src"><span class="prs">보도</span> 헤럴드경제(무인점포) · 나머지는 기획 판단</div></div>'''
r2=s.index('</aside>',s.index('<aside class="rail">',a)); s=s[:r2]+card+s[r2:]
s=s.replace('기획서 v2.3 ·','기획서 v2.4 ·')
open(dst,'w').write(s); print('ok')
