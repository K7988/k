import sys
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
M='#D6246E'; INK='#1B2A2F'; G='#7F8A88'; LG='#CDD3D2'; DG='#5E6866'
F='font-family="IBM Plex Sans KR, sans-serif"'
def hb(items,vmax,W=620,lw=120,unit=''):
    o=f'<svg viewBox="0 0 {W} {len(items)*26+6}" width="100%" {F}>'
    for i,(l,v,c) in enumerate(items):
        w=v/vmax*(W-lw-60); o+=f'<text x="{lw-6}" y="{i*26+16}" font-size="11.5" text-anchor="end" fill="{INK}">{l}</text><rect x="{lw}" y="{i*26+5}" width="{w:.0f}" height="15" fill="{c}"/><text x="{lw+w+5:.0f}" y="{i*26+16}" font-size="11.5" font-weight="700" fill="{M if c==M else INK}">{v}{unit}</text>'
    return o+'</svg>'
survey=hb([('된장찌개',24.5,G),('부대찌개',13.5,M),('파스타',11.1,G),('찹스테이크',10.2,G),('갈비탕',8.8,G),('밀푀유나베',7.8,M)],28,W=620,lw=90,unit='%')
# fit heatmap
cols=['테이블 10분 조리','술 궁합','사진','포장 재구매']
rows=[('곱창 · 소곱창 전골',[3,5,4,4]),('밀푀유나베',[4,4,5,4]),('부대찌개',[4,4,3,5]),('쭈꾸미 · 낙지 철판',[5,5,4,3]),('차돌 숙주 · 불고기',[5,5,4,4]),('감바스',[5,4,5,3]),('마라샹궈 · 마라탕',[4,5,4,3]),('떡볶이',[5,3,3,4]),('닭갈비',[4,5,3,4]),('곰탕 · 만둣국',[3,2,2,5]),('된장찌개',[3,2,1,4])]
cw=88; L=150; rh=24; W=L+cw*len(cols)+60; H=len(rows)*rh+34
hm=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}>'
for j,c in enumerate(cols): hm+=f'<text x="{L+j*cw+cw/2}" y="14" font-size="10.5" text-anchor="middle" fill="{DG}">{c}</text>'
hm+=f'<text x="{L+len(cols)*cw+30}" y="14" font-size="10.5" text-anchor="middle" fill="{DG}">합계</text>'
shade={1:'#F1F2F2',2:'#E3E6E6',3:'#CDD3D2',4:'#9AA6A4',5:M}
for i,(n,v) in enumerate(rows):
    y=22+i*rh; tot=sum(v); top=tot>=17
    hm+=f'<text x="{L-8}" y="{y+16}" font-size="11.5" text-anchor="end" fill="{M if top else INK}" font-weight="{700 if top else 400}">{n}</text>'
    for j,x in enumerate(v): hm+=f'<rect x="{L+j*cw+1}" y="{y+1}" width="{cw-2}" height="{rh-2}" fill="{shade[x]}"/><text x="{L+j*cw+cw/2}" y="{y+16}" font-size="11" text-anchor="middle" fill="{"#fff" if x>=4 else INK}">{x}</text>'
    hm+=f'<text x="{L+len(cols)*cw+30}" y="{y+16}" font-size="12" font-weight="700" text-anchor="middle" fill="{M if top else INK}">{tot}</text>'
hm+='</svg>'
sec=f'''
<section id="sB">
  <div class="sh"><span class="no">B</span><h2>요리별 밀키트 사례 · 씨파이브 메뉴 적합도</h2><span class="en">MEAL KIT CASES BY DISH</span></div>
<div class="sbody"><div class="sc">
  <div class="msg">밀키트는 <b class="g">찌개 · 전골 · 탕</b>처럼 냄비 하나로 끝나는 한식이 가장 많이 팔립니다.<br>씨파이브는 그중 <b class="g">10분 안에 끝나고 술과 맞는 전골 · 철판 메뉴</b>를 주력으로, 곰탕 · 만둣국은 마무리 · 포장용으로 씁니다.</div>
  <p>국내에서 많이 팔리거나 자주 찾는 밀키트를 요리 종류별로 묶고, 씨파이브 매장(테이블 인덕션 · 2~4인 · 술자리)에 맞는지 점수로 봤습니다. 판매 · 설문 수치는 보도와 온라인 조사 기준이며, 적합도 점수는 제가 매긴 정성 평가입니다.</p>
  <h4 class="h4">요리 종류별 대표 사례</h4>
  <table><tr><th style="width:110px">종류</th><th style="width:150px">대표 메뉴</th><th>국내 사례 · 시장 반응</th><th style="width:150px">씨파이브 활용</th></tr>
  <tr><td class="k">국물 · 탕</td><td><b>곰탕</b> · 갈비탕 · <b>만둣국</b></td><td>하동관이 NS홈쇼핑과 ‘하동가곰탕’ 출시(2020, 700g × 10팩 6만 9,900원) — 맛집 이름이 붙은 탕 간편식. 갈비탕은 ‘자주 먹는 밀키트’ 설문 8.8%. 만둣국 전용 밀키트 출시 사례는 찾지 못했고, 사골곰탕에 만두를 더해 먹는 방식이 일반적</td><td><b class="g">마무리 · 해장 · 포장</b>: 술자리 끝 ‘곰탕 만둣국’ 소용량, 다음 날 아침용 포장 키트</td></tr>
  <tr><td class="k">찌개</td><td>된장찌개 · <b>부대찌개</b> · 김치찌개</td><td>설문 1위 된장찌개(24.5%), 2위 부대찌개(13.5%). 이마트 ‘피코크 어메이징 부대찌개’ 86만 개 판매 보도(과거), 프레시지 판매 상위 10개 중 6개가 찌개 · 전골류(2022)</td><td>부대찌개는 단체 · 대학가 안주, 된장찌개는 식사 보조</td></tr>
  <tr><td class="k">전골 · 나베</td><td><b>곱창전골</b> · <b>밀푀유나베</b> · 만두전골 · 불고기전골</td><td>소셜 검색어 1위 곱창전골, 전골류에서 밀푀유나베 · 불고기전골 주목(2023.9, 카덱스 분석 보도). 밀푀유나베는 2019년 이마트 밀키트 첫 출시 6종에 포함</td><td><b class="g">주력</b>: 냄비째 나눠 먹고 사진이 잘 나옴</td></tr>
  <tr><td class="k">볶음 · 철판</td><td>쭈꾸미 · 닭갈비 · 차돌 숙주 · 찹스테이크</td><td>찹스테이크 설문 10.2%. 철판 볶음류는 조리 시간이 짧고 술안주로 많이 찾음</td><td><b class="g">주력</b>: 5~10분 철판, 불맛 연출</td></tr>
  <tr><td class="k">분식</td><td>떡볶이 · 로제떡볶이</td><td>소셜 검색어 상위(2023.9). 두끼처럼 매장 셀프 조리로도 검증된 메뉴</td><td>사이드 · 2차 안주, 마지막 볶음밥</td></tr>
  <tr><td class="k">양식</td><td>감바스 · 파스타</td><td>파스타 설문 11.1%. 감바스는 와인 · 하이볼 안주로 인기</td><td>하이볼 · 와인 페어링, 여성 · 소모임</td></tr>
  <tr><td class="k">해외 요리</td><td>마라탕 · 마라샹궈 · 스키야키 · 훠궈</td><td>마라탕 소셜 검색어 상위(2023.9). 하이디라오 자가발열 훠궈처럼 해외 브랜드 키트도 유통</td><td>시즌 · 이색 키트(월 교체)</td></tr></table>
  <h4 class="h4">‘자주 먹는 밀키트’ 응답 비율</h4>{survey}
  <p class="note">2025년 3월 온라인 설문 결과를 인용한 자료 기준(원 조사 기관 미확인). 판매량이 아니라 응답 비율이며, 마젠타는 씨파이브 주력 후보.</p>
  <h4 class="h4">씨파이브 메뉴 적합도 (1~5점, 정성 평가)</h4>{hm}
  <p class="note">테이블 10분 조리: 인덕션 1대로 10분 안팎에 끝나는가 · 술 궁합: 소주 · 맥주 · 하이볼 안주로 어울리는가 · 사진: C3 촬영에서 눈에 띄는가 · 포장 재구매: 집에서 다시 만들기 쉬운가. 합계 17점 이상을 마젠타로 표시.</p>
  <div class="box"><b>메뉴 구성 제안</b><ul style="margin-top:4px">
    <li><b class="g">시그니처 6종(09장 준비 단계)</b>: 곱창전골 · 밀푀유나베 · 쭈꾸미 철판 · 차돌 숙주 · 감바스 · 마라샹궈. 적합도 17점 이상 4종에, 겨울 수요가 큰 곱창전골과 이색 메뉴 마라샹궈(각 16점)를 더해 전골 2 · 철판 2 · 양식 1 · 해외 1로 겹치지 않게.</li>
    <li><b class="g">조합 전제</b>: 이주의 요리사(09장)용으로 ‘베이스 + 토핑’ 구조. 예) 밀푀유나베 + 마라 소스, 쭈꾸미 + 치즈 감자, 부대찌개 + 라면 사리.</li>
    <li><b class="g">마무리 · 포장 라인</b>: 곰탕 만둣국 · 볶음밥 키트. 매장에서는 마지막 한 그릇, C5 포장에서는 ‘다음 날 아침 해장 키트’로 판매.</li>
    <li><b class="g">시즌 교체</b>: 겨울 전골(곱창 · 만두), 여름 철판 · 냉채, 축제 시즌 단체용 부대찌개 대용량.</li>
    <li>곰탕처럼 육수를 오래 끓이는 메뉴는 매장에서 만들지 않고 <b>완성 육수를 OEM으로 받아</b> 데우기만 합니다(10분 조리 원칙 유지).</li>
  </ul></div>
</div><aside class="rail"><div class="rt">근거 데이터</div>
<div class="card"><h3>한식 냄비 요리가 강세</h3><ul class="rl"><li>프레시지 판매 상위 10개 중 6개가 찌개 · 전골류(2022)</li><li>피코크 어메이징 부대찌개 86만 개 판매(과거 보도)</li><li>소셜 검색어 1위 곱창전골, 상위 떡볶이 · 마라탕(2023.9)</li></ul><div class="src"><span class="prs">보도</span> 푸드아이콘 · 식품외식경제 · 카덱스 분석(부산일보)</div></div>
<div class="card"><h3>맛집 탕 간편식 사례</h3><div class="kpis"><div class="kpi"><div class="v">6.99만 원</div><div class="l">하동관 하동가곰탕</div><div class="s">700g × 10팩 (2020)</div></div><div class="kpi"><div class="v g">6종</div><div class="l">씨파이브 시그니처</div><div class="s">전골 · 철판 중심</div></div></div><div class="src"><span class="prs">보도</span> ZDNet Korea · <span class="tag">가정</span> 메뉴 제안</div></div>
</aside></div>
</section>
'''
e=s.index('</section>',s.index('<section id="sA">'))+len('</section>')
s=s[:e]+sec+s[e:]
s=s.replace('<a href="#sA"><b>A</b>세계 밀키트 정리</a>','<a href="#sA"><b>A</b>세계 밀키트 정리</a>\n  <a href="#sB"><b>B</b>요리별 밀키트 사례</a>',1)
links=' · '.join(f'<a href="{u}">{t}</a>' for t,u in [('카덱스 밀키트 인기 분석(부산일보)','https://www.busan.com/view/busan/view.php?code=2023101118104633584'),('밀키트 찌개 · 전골 인기(푸드아이콘)','https://www.foodicon.co.kr/news/articleView.html?idxno=20967'),('밀키트 전성시대(식품외식경제)','https://foodbank.co.kr/news/articleView.html?idxno=62407'),('하동관 곰탕 간편식(ZDNet Korea)','https://zdnet.co.kr/view/?no=20201223110343'),('이마트 밀키트 첫 출시 6종(한국경제)','https://www.hankyung.com/economy/article/2019061037571')])
s=s.replace('<footer>\n  <b>출처</b> · ','<footer>\n  <b>출처</b> · '+links+' · ',1)
s=s.replace('기획서 v3.0 ·','기획서 v3.1 ·')
open(dst,'w').write(s); print('ok')
