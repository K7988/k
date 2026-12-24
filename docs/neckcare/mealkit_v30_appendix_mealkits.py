import sys
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
M='#D6246E'; INK='#1B2A2F'; G='#7F8A88'; LG='#CDD3D2'; DG='#5E6866'
F='font-family="IBM Plex Sans KR, sans-serif"'
def vb(items,ymax,W=300,H=190,fmt='{:,}',unit=''):
    L,T,B=8,20,36; ph=H-T-B; bw=(W-2*L)/len(items)
    o=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}><line x1="{L}" y1="{T+ph}" x2="{W-L}" y2="{T+ph}" stroke="{INK}"/>'
    for i,(lab,v,c) in enumerate(items):
        h=v/ymax*ph; x=L+i*bw+bw*.2; w=bw*.6
        o+=f'<rect x="{x:.0f}" y="{T+ph-h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{c}"/><text x="{x+w/2:.0f}" y="{T+ph-h-5:.0f}" font-size="11.5" font-weight="700" text-anchor="middle" fill="{M if c==M else INK}">{fmt.format(v)}{unit}</text>'
        for k,ln in enumerate(lab.split('\n')): o+=f'<text x="{x+w/2:.0f}" y="{T+ph+14+k*12}" font-size="10" text-anchor="middle" fill="{DG}">{ln}</text>'
    return o+'</svg>'
def hb(items,vmax,W=300,lw=100,unit='',fmt='{:,}'):
    o=f'<svg viewBox="0 0 {W} {len(items)*26+6}" width="100%" {F}>'
    for i,(l,v,c) in enumerate(items):
        w=v/vmax*(W-lw-62); o+=f'<text x="{lw-6}" y="{i*26+16}" font-size="11" text-anchor="end" fill="{INK}">{l}</text><rect x="{lw}" y="{i*26+5}" width="{w:.0f}" height="15" fill="{c}"/><text x="{lw+w+5:.0f}" y="{i*26+16}" font-size="11" font-weight="700" fill="{M if c==M else INK}">{fmt.format(v)}{unit}</text>'
    return o+'</svg>'
kr=vb([('2021년 전망\n(2025년치)',7253,LG),('2023\n실적',3821,G),('2024\n업계 추정',4000,M)],8000,unit='억')
fr=vb([('2022',31,G),('2023',23,G),('2024',19,G),('2025\n1분기',16,G),('2025\n2분기',15,M)],35,W=300,unit='%')
hf=hb([('2024',5529,G),('2025',4702,M)],6000,lw=50,unit='백만 €')
# type map chart: x = 손님 조리 참여, y = 경험(매장) vs 배송
pts=[('구독 배송형',34,26,G),('유통 PB · 전문 브랜드',44,36,G),('RMR · 맛집 키트',50,48,G),('预制菜 · 완조리',8,8,G),('자가발열 훠궈',16,40,G),('체험 외식형 (두끼 등)',72,82,DG),('C FIVE',84,92,M)]
W,H,L,T=330,250,30,14; pw,ph=W-L-10,H-T-40
X=lambda v:L+v/100*pw; Y=lambda v:T+ph-v/100*ph
mp=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}><line x1="{L}" y1="{T}" x2="{L}" y2="{T+ph}" stroke="{INK}"/><line x1="{L}" y1="{T+ph}" x2="{L+pw}" y2="{T+ph}" stroke="{INK}"/>'
mp+=f'<rect x="{X(60):.0f}" y="{T}" width="{X(100)-X(60):.0f}" height="{Y(60)-T:.0f}" fill="#FBE9F0"/>'
for n,x,y,c in pts:
    r=8 if c==M else 5; anchor='end' if x>70 and c!=M else 'start'; dx=-9 if anchor=='end' else 9
    if c==M: anchor,dx='end',-11
    mp+=f'<circle cx="{X(x):.0f}" cy="{Y(y):.0f}" r="{r}" fill="{c}"/><text x="{X(x)+dx:.0f}" y="{Y(y)+4:.0f}" font-size="{12 if c==M else 10.5}" font-weight="{700 if c in (M,DG) else 400}" text-anchor="{anchor}" fill="{M if c==M else INK}">{n}</text>'
mp+=f'<text x="{L+pw}" y="{T+ph+18}" font-size="10.5" text-anchor="end" fill="{DG}">손님이 직접 조리하는 정도 →</text><text x="{L-8}" y="{T+4}" font-size="10.5" fill="{DG}" transform="rotate(-90 {L-8} {T+4})" text-anchor="end">매장 경험 · 함께 즐기기 →</text></svg>'
sec=f'''
<div class="part"><span>APPENDIX</span>부록</div>
<section id="sA">
  <div class="sh"><span class="no">A</span><h2>국내외 대표 밀키트 · 유형별 정리</h2><span class="en">MEAL KITS WORLDWIDE</span></div>
<div class="sbody"><div class="sc">
  <div class="msg">밀키트 시장은 한국 · 해외 모두 <b class="g">‘배송 · 판매만으로는 성장이 멈춘’</b> 단계입니다.<br>반대로 매장 경험과 결합한 셀프 조리 업태는 오래 살아남았습니다 — 씨파이브가 서는 자리입니다.</div>
  <p>한국 · 일본 · 중국 · 미국 · 유럽의 대표 밀키트를 <b>판매 방식</b>에 따라 다섯 유형으로 나눴습니다. 수치는 기업 공시 · 언론 보도 기준이며 나라 · 시점 · 집계 범위가 서로 달라, <b>나라끼리 크기를 직접 비교하지 않고 흐름만</b> 봅니다.</p>
  <h4 class="h4">유형 1~5 한눈에</h4>
  <table><tr><th style="width:130px">유형</th><th>방식</th><th>대표 브랜드 (나라)</th><th style="width:170px">흐름</th></tr>
  <tr><td class="k">① 구독 배송형</td><td>주 단위로 레시피 · 손질 재료를 집으로 배송</td><td>HelloFresh (독일 → 미국 · 유럽), Blue Apron (미국), Marley Spoon · Dinnerly (독일 · 호주 · 미국), Kit Oisix · ヨシケイ (일본)</td><td>성숙 · 축소. HelloFresh 2025년 매출 −9%, Blue Apron 매각</td></tr>
  <tr><td class="k">② 유통 PB · 전문 브랜드형</td><td>마트 · 편의점 · 온라인몰에서 한 번씩 구매</td><td>프레시지 · 마이셰프 · hy 잇츠온 · CJ 쿡킷 · 이마트 피코크 (한국)</td><td>한국 시장 정체, 대형마트 PB가 약 60%</td></tr>
  <tr><td class="k">③ RMR · 맛집 키트형</td><td>유명 식당 · 셰프 메뉴를 밀키트로</td><td>이마트 RMR, CU × 매드포갈릭 (한국), 하이디라오 자가발열 훠궈 (중국)</td><td>‘가게 이름’이 판매를 끌어올림</td></tr>
  <tr><td class="k">④ 预制菜 · 완조리형</td><td>데우기만 하면 되는 조리 완료 요리, B2B 중앙 주방 포함</td><td>盒马 · 叮咚买菜 등 즉시배송 플랫폼 (중국)</td><td>규모는 가장 크지만 안전 · 신뢰 논란</td></tr>
  <tr><td class="k">⑤ 체험 외식형</td><td>매장에서 재료를 골라 직접 조리</td><td>두끼 (한국), 串家物語 · Yakiniku Like (일본), 하이디라오 매장 (중국)</td><td><b class="g">오래 유지 · 해외 확장</b></td></tr></table>
  <div class="trend"><div><h4>유형 지도</h4>{mp}<p class="note" style="margin-top:0">위치는 공개 자료 기반 정성 평가이며 측정값이 아닙니다.</p></div>
  <div><h4>한국 밀키트 시장: 전망과 실제</h4>{kr}<p class="note" style="margin-top:0">2021년 유로모니터 전망(2025년 7,253억 원) 대비 실제는 절반 수준. 2024년은 업계 추정치(보도).</p></div></div>
  <h4 class="h4">나라별 대표 밀키트</h4>
  <table><tr><th style="width:90px">나라</th><th style="width:170px">대표 브랜드</th><th>특징 · 최근 수치</th><th style="width:90px">유형</th></tr>
  <tr><td class="k">한국</td><td>프레시지</td><td>전문 브랜드 1위였으나 점유율 31%(2022) → 15%(2025년 2분기, 닐슨). 연결 매출 5,298억(2022) → 1,802억 원(2024)</td><td>②</td></tr>
  <tr><td class="k">한국</td><td>마이셰프</td><td>PB · OEM 포함 점유율 14%(2025년 2분기)로 프레시지 추격. 자사 온라인몰은 종료, 외부 채널 중심</td><td>②</td></tr>
  <tr><td class="k">한국</td><td>이마트 피코크 · RMR, 편의점</td><td>맛집 협업 RMR 확대(CU × 매드포갈릭 등). 대형마트 PB가 전체 밀키트의 약 60%</td><td>② ③</td></tr>
  <tr><td class="k">한국</td><td>두끼</td><td>재료를 골라 직접 끓이는 즉석 떡볶이 뷔페. 국내 222곳 · 해외 156곳(2023.9)</td><td>⑤</td></tr>
  <tr><td class="k">일본</td><td>Kit Oisix (오이식스)</td><td>‘주식 · 반찬 2품을 20분에’ 정기 배송 키트. 코스 회원 약 25만 명(2026년 3월기 상반기 자료)</td><td>①</td></tr>
  <tr><td class="k">일본</td><td>ヨシケイ (요시케이)</td><td>저녁 식재료 · 레시피 매일 배달의 원조 격, 최대 업체로 알려짐(그룹 연 매출 약 870억 엔 보도, 공식 확인 못함)</td><td>①</td></tr>
  <tr><td class="k">일본</td><td>串家物語 · Yakiniku Like</td><td>고른 재료를 직접 튀기는 뷔페, 1인 고기 그릴(06장)</td><td>⑤</td></tr>
  <tr><td class="k">중국</td><td>预制菜 (예제채)</td><td>2025년 판매 6,173억 위안(+27.3%, 증권시보 인용 보도). 2022년 전망(8,317억)보다는 작음</td><td>④</td></tr>
  <tr><td class="k">중국</td><td>盒马 · 叮咚买菜</td><td>즉시배송 플랫폼 3사의 预制 · 냉동식품 판매 합계 약 500억 위안(2025, 추정)</td><td>④</td></tr>
  <tr><td class="k">중국</td><td>하이디라오 자가발열 훠궈</td><td>훠궈 식당 브랜드가 가정용 키트로 확장, 해외 아시아 마트 · 온라인에서도 판매</td><td>③</td></tr>
  <tr><td class="k">미국 · 유럽</td><td>HelloFresh</td><td>세계 최대. 2025년 그룹 매출 약 68억 유로(−9%), 밀키트 부문 47억 유로(−15%). 신규 할인 대신 수익성 중심으로 전환</td><td>①</td></tr>
  <tr><td class="k">미국</td><td>Blue Apron</td><td>2023년 Wonder에 약 1억 300만 달러로 매각, 물류 자산은 FreshRealm으로</td><td>①</td></tr>
  <tr><td class="k">미국 · 호주</td><td>Marley Spoon · Dinnerly</td><td>미국 운영 자산을 FreshRealm에 2,400만 달러에 매각</td><td>①</td></tr></table>
  <div class="trend"><div><h4>프레시지 점유율 (닐슨, 전문업체 기준)</h4>{fr}</div><div><h4>HelloFresh 밀키트 부문 매출</h4>{hf}<p class="note" style="margin-top:2px">회사 FY2025 보도자료. 그룹 전체 매출은 약 68억 유로.</p>
  <h4 style="margin-top:10px">Kit Oisix 코스 회원</h4><div class="kpis"><div class="kpi"><div class="v">약 25만 명</div><div class="l">2026년 3월기 상반기</div><div class="s">회사 자료 인용 분석</div></div></div></div></div>
  <div class="box"><b>씨파이브에 주는 시사점</b><ul style="margin-top:4px">
    <li><b class="g">키트만 파는 사업은 어렵다:</b> 한국 밀키트 시장은 전망의 절반 수준에서 멈췄고, 대형마트 PB가 약 60%를 차지합니다. 씨파이브는 키트 회사가 아니라 <b>키트를 맛보게 하는 술집</b>으로 시작해야 합니다.</li>
    <li><b class="g">구독보다 ‘먹어 본 뒤 구매’:</b> 세계 1위 HelloFresh도 매출이 줄고 Blue Apron · Marley Spoon은 매각됐습니다. 구독 배송은 고객을 붙잡기 어렵습니다. C5 포장은 구독이 아니라 매장 경험 직후의 구매로 설계합니다.</li>
    <li><b class="g">가게 이름이 키트를 판다:</b> RMR과 하이디라오처럼, 매장이 알려지면 키트가 팔립니다. 매장 브랜드를 먼저 키운 뒤 키트 유통(13장)으로 가는 순서가 맞습니다.</li>
    <li><b class="g">신뢰는 표시에서:</b> 중국 预制菜는 크지만 안전 논란이 있습니다. 원산지 · 알레르기 · 제조일 표시를 처음부터 분명히 합니다(05장 ⑤).</li>
    <li><b class="g">오래 남은 것은 체험형:</b> 두끼 · 串家物語 · Yakiniku Like처럼 매장에서 직접 조리하는 업태는 오래 유지되고 해외로 확장했습니다. 씨파이브는 여기에 <b>술 · 사진 · 포장</b>을 더합니다.</li>
  </ul></div>
  <p class="note">대만 · 동남아 밀키트는 이번 조사에서 믿을 만한 수치를 찾지 못해 넣지 않았습니다. 수치는 기준 시점 · 집계 범위가 서로 다르므로 원문 확인이 필요합니다.</p>
</div><aside class="rail"><div class="rt">근거 데이터</div>
<div class="card"><h3>한국 밀키트 시장</h3><div class="kpis"><div class="kpi"><div class="v">약 4,000억</div><div class="l">2024 업계 추정</div><div class="s">원</div></div><div class="kpi"><div class="v g">약 60%</div><div class="l">대형마트 PB 비중</div><div class="s">전체 시장</div></div></div><div class="src"><span class="prs">보도</span> 네이트 뉴스(2025.6 · 2025.8) · 유로모니터 전망 인용</div></div>
<div class="card"><h3>해외 구독형의 후퇴</h3><ul class="rl"><li>HelloFresh 2025 매출 −9%, 밀키트 부문 −15%</li><li>Blue Apron → Wonder 매각 (2023, 약 1.03억 달러)</li><li>Marley Spoon 미국 자산 → FreshRealm (2,400만 달러)</li></ul><div class="src"><span class="ofc">공시</span> HelloFresh FY2025 보도자료 · <span class="prs">보도</span> Restaurant Business · Supermarket News</div></div>
<div class="card"><h3>중국 预制菜</h3><div class="kpis"><div class="kpi"><div class="v">6,173억</div><div class="l">2025 판매</div><div class="s">위안, +27.3%</div></div><div class="kpi"><div class="v">약 500억</div><div class="l">즉시배송 3사</div><div class="s">위안, 추정</div></div></div><div class="src"><span class="prs">보도</span> 증권시보 인용 · 업계 추정, 정의 상이</div></div>
</aside></div>
</section>
'''
e=s.index('</section>',s.index('<section id="s14">'))+len('</section>')
s=s[:e]+sec+s[e:]
s=s.replace('  <div class="sub">항목을 누르면','  <div class="pt"><b>APPENDIX</b> 부록</div>\n  <a href="#sA"><b>A</b>세계 밀키트 정리</a>\n  <div class="sub">항목을 누르면',1)
links=' · '.join(f'<a href="{u}">{t}</a>' for t,u in [
 ('밀키트 시장 정체 · IP 사업(네이트 뉴스)','https://news.nate.com/view/20250616n18671'),('마이셰프 · 프레시지 점유율(네이트 뉴스)','https://news.nate.com/view/20250824n05809'),('성숙기 밀키트 시장(뉴데일리)','https://biz.newdaily.co.kr/site/data/html/2026/10/12/2026101200096.html'),
 ('HelloFresh FY2025 보도자료','https://assets.ctfassets.net/irplh84t0tdt/KsN160DAmoiGZDlgY1q4J/97be2657dcfd6aaa47abb50e0710606f/HelloFresh_Group_Press_Release_Q4_FY_2025.pdf'),('Wonder의 Blue Apron 인수','https://www.restaurantbusinessonline.com/financing/wonder-completes-acquisition-blue-apron-103m'),('FreshRealm의 Marley Spoon 자산 인수','https://www.supermarketnews.com/mergers-acquisitions/freshrealm-acquires-meal-kit-company-marley-spoon-assets-for-24m'),
 ('Oisix 기업 분석(Kit Oisix 회원)','https://kabugraph.com/articles/oisix-3182-analysis'),('중국 预制菜 2026 리포트','https://faxiangongchang.com/en/reports/china-frozen-food-prepared-meal-2026'),('이마트 RMR 밀키트(아시아경제)','https://www.asiae.co.kr/en/article/2025090219285455843')])
s=s.replace('<footer>\n  <b>출처</b> · ','<footer>\n  <b>출처</b> · '+links+' · ',1)
s=s.replace('기획서 v2.9 ·','기획서 v3.0 ·')
open(dst,'w').write(s); print('ok')
