import sys,io,base64
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
M='#D6246E'; INK='#1B2A2F'; G='#7F8A88'; LG='#CDD3D2'; DG='#5E6866'; AMB='#F2A33A'
F='font-family="IBM Plex Sans KR, sans-serif"'
D='/tmp/claude-0/s/469348410141/scratchpad/dlimg/'
def img(fn,r=1.6,w=560):
    im=Image.open(D+fn+'.jpg').convert('RGB'); W,H=im.size
    if W/H>r: nw=int(H*r); im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
    else: nh=int(W/r); im=im.crop((0,(H-nh)//2,W,(H-nh)//2+nh))
    im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'JPEG',quality=70,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def combo(parts,result,colors):
    n=len(parts); W=300; bw=62; gap=14; x=6
    o=f'<svg viewBox="0 0 {W} 84" width="100%" {F}>'
    for i,(p,c) in enumerate(zip(parts,colors)):
        o+=f'<rect x="{x}" y="14" width="{bw}" height="50" rx="6" fill="{c}"/><rect x="{x}" y="14" width="{bw}" height="12" rx="6" fill="#00000022"/>'
        for k,ln in enumerate(p.split('\n')): o+=f'<text x="{x+bw/2}" y="{44+k*12-(6 if "\n" in p else 0)}" font-size="10.5" font-weight="700" text-anchor="middle" fill="#fff">{ln}</text>'
        x+=bw
        if i<n-1: o+=f'<text x="{x+gap/2-1}" y="45" font-size="16" font-weight="700" text-anchor="middle" fill="{DG}">+</text>'; x+=gap
    o+=f'<path d="M{x+4} 39 h14 m-5 -5 l5 5 l-5 5" stroke="{INK}" stroke-width="2" fill="none"/>'; x+=24
    rw=W-x-4; o+=f'<ellipse cx="{x+rw/2}" cy="54" rx="{rw/2}" ry="10" fill="{LG}"/><path d="M{x} 40 a{rw/2} 22 0 0 0 {rw} 0 z" fill="{M}"/>'
    for k,ln in enumerate(result.split('\n')): o+=f'<text x="{x+rw/2}" y="{30-(len(result.split(chr(10)))-1)*6+k*12}" font-size="11" font-weight="700" text-anchor="middle" fill="{M}">{ln}</text>'
    return o+'</svg>'
def chip(t,c=INK): return f'<span style="display:inline-block;font-size:11px;font-weight:700;color:#fff;background:{c};padding:2px 8px;margin:0 4px 4px 0">{t}</span>'
cases=[
 dict(no='C-1',title='짜파구리',brand=[('농심','#3A4648'),('한국 → 세계',G)],photo='u_1585032226651-759b368d7246',cap='라면 두 가지를 섞는 ‘모디슈머’ 조합 (이미지는 분위기 참고)',
  combo=(['짜파게티','너구리'],'짜파구리',[DG,G]),
  what='영화 〈기생충〉(2019) 장면이 아카데미 수상(2020) 후 SNS에서 따라 하기 영상으로 번짐. 농심은 PPL 없이, 수상 후 유튜브에 조리법을 11개 언어로 공개',
  result=[('2배+','짜파게티 해외 매출 (2020.2)'),('제품화','앵그리 짜파구리 · 컵라면')],
  lesson='조합에 <b class="g">이름</b>이 붙으면 퍼진다. 회사가 레시피를 <b class="g">공식화</b>하면 확산이 빨라진다.'),
 dict(no='C-2',title='까르보 불닭 + 치즈 · 우유',brand=[('삼양식품','#3A4648'),('미국 · TikTok',G)],photo='v_1621996346565-e3dbc646d9a9',cap='크림 · 치즈를 더한 매운 면 (이미지는 분위기 참고)',
  combo=(['까르보\n불닭','우유\n· 치즈','계란\n노른자'],'꾸덕\n까르보',[M,AMB,G]),
  what='까르보 불닭에 우유 · 치즈 · 계란을 더한 레시피가 숏폼으로 확산. 생일 선물로 받고 우는 아이 영상이 1억 뷰를 넘자 회사가 직접 찾아가 응답',
  result=[('1억 뷰','TikTok 영상 하나'),('8배','미국 매출 3년 증가, 4억 달러+')],
  lesson='<b class="g">숏폼 영상 하나</b>가 매출을 바꾼다. 손님 영상에 브랜드가 <b class="g">직접 반응</b>하면 팬이 된다.'),
 dict(no='C-3',title='사리곰탕 크림 파스타',brand=[('마이셰프','#3A4648'),('농심 사리곰탕',G)],photo='v_1559847844-5315695dadae',cap='라면 국물을 베이스로 한 요리 (이미지는 분위기 참고)',
  combo=(['사리곰탕\n라면','우유\n· 치즈','청양\n고추'],'청양크림\n파스타',[DG,AMB,'#5B8C3A']),
  what='유명인 유튜브 영상 뒤 인스타그램 · 숏폼에서 따라 하기가 번지자, 밀키트 회사가 그 조합을 그대로 ‘청양크림 사리곰탕 파스타’ 밀키트로 출시',
  result=[('20.5만','#꿀조합 인스타 게시물'),('밀키트화','SNS 레시피 → 정식 상품')],
  lesson='손님이 만든 조합을 <b class="g">그대로 상품으로</b> 만들면, 이미 검증된 메뉴가 된다.'),
 dict(no='C-4',title='국물라볶이 + 떡 · 반숙란',brand=[('팔도 왕뚜껑','#3A4648'),('편의점',G)],photo='u_1569718212165-3a8278d5f624',cap='반숙란 · 토핑을 더한 국물 면 요리 (이미지는 분위기 참고)',
  combo=(['국물\n라볶이','떡','반숙란\n· 치즈'],'나만의\n라볶이',[M,LG,AMB]),
  what='SNS에서 떡 · 반숙란 · 치즈를 더해 먹는 레시피가 퍼지며 판매가 급증',
  result=[('600만 개','출시 4개월여 누적 판매'),('토핑','조합 여지가 인기 요인')],
  lesson='완성품보다 <b class="g">더할 여지가 있는 베이스</b>가 SNS에서 더 많이 공유된다.'),
 dict(no='C-5',title='마라 + 기존 메뉴',brand=[('아웃백','#3A4648'),('마라탕 전문점',G)],photo='v_1555939594-58d7cb561ad1',cap='매운 소스 하나로 메뉴를 바꾸는 변주 (이미지는 분위기 참고)',
  combo=(['투움바\n파스타','마라\n소스'],'마라\n투움바',[DG,'#B5341C']),
  what='마라가 마라탕을 넘어 파스타 · 떡볶이 · 국밥에 섞이는 흐름. 아웃백은 마라 투움바 파스타를 평일 팝업으로 냈다가 정규 메뉴로 전환. 마라탕은 토핑을 골라 담는 방식으로 사진 인증이 많고, 소비자물가지수 품목에도 새로 들어감',
  result=[('7,000개','3주 팝업 판매'),('71%','구매자 중 20~30대')],
  lesson='<b class="g">베이스 + 소스</b> 구조면 메뉴 수를 늘리지 않고도 새 조합을 계속 낼 수 있다.'),
 dict(no='C-6',title='コンビニアレンジ (편의점 어레인지)',brand=[('세븐일레븐 재팬','#3A4648'),('X · TikTok',G)],photo='u_1556910103-1c02745aae4d',cap='편의점 상품을 집에서 한 단계 더 (이미지는 분위기 참고)',
  combo=(['蒙古\nタンメン','밥 반찬\n토핑'],'아레인지\n한 그릇',[ '#B5341C',G]),
  what='일본에서는 편의점 상품을 섞어 새 요리를 만드는 ‘아레인지’가 X · TikTok에서 꾸준히 화제. 세븐일레븐은 롤캐비지에 생크림 · 치즈를 더해 10분 안에 그라탱으로 만드는 공식 레시피를 소개',
  result=[('10분','공식 아레인지 레시피'),('일본','편의점발 조합 문화')],
  lesson='회사가 <b class="g">공식 조합 레시피</b>를 먼저 제안하면 따라 하기가 쉬워진다.'),
]
cards=''
for c in cases:
    res=''.join(f'<div class="kpi"><div class="v {"g" if i==0 else ""}">{v}</div><div class="l">{l}</div></div>' for i,(v,l) in enumerate(c['result']))
    cards+=f'''<div style="border:1px solid #CDD3D2;background:#fff;margin:0 0 14px;display:grid;grid-template-columns:240px 1fr;gap:0">
  <div><img src="{img(c['photo'])}" alt="{c['cap']}" style="width:100%;height:100%;object-fit:cover;display:block;min-height:170px"></div>
  <div style="padding:12px 16px 10px">
    <div style="display:flex;align-items:baseline;gap:8px;margin-bottom:4px"><span style="font-size:11px;font-weight:700;color:{M}">{c['no']}</span><span style="font-family:Noto Sans KR;font-size:16px;font-weight:900">{c['title']}</span></div>
    <div>{''.join(chip(t,col) for t,col in c['brand'])}</div>
    <div style="max-width:330px;margin:2px 0 4px">{combo(*c['combo'])}</div>
    <p style="font-size:12.5px;margin:0 0 6px">{c['what']}</p>
    <div class="kpis" style="margin:4px 0 6px">{res}</div>
    <p style="font-size:12.5px;margin:0;padding-top:6px;border-top:1px dashed #CDD3D2"><b>씨파이브에 주는 힌트</b> · {c['lesson']}</p>
  </div></div>'''
sec=f'''
<section id="sC">
  <div class="sh"><span class="no">C</span><h2>SNS 조합 요리 실제 사례</h2><span class="en">COMBO RECIPES ON SNS</span></div>
<div class="sbody"><div class="sc">
  <div class="msg">‘두 가지를 섞어 나만의 요리를 만든다’는 놀이는 이미 SNS에서 매출을 바꿨습니다.<br>씨파이브의 <b class="g">이주의 요리사 · 손님 레시피</b>는 이 검증된 흐름을 매장 안으로 가져옵니다.</div>
  <p>제품이나 밀키트를 조합해 새 요리를 만들고 SNS에 올린 사례 중, 언론 보도로 확인되는 6건을 정리했습니다. 각 사례는 <b>무엇을 섞었나(조합 도식) → 어떻게 퍼졌나 → 결과 수치 → 씨파이브에 주는 힌트</b> 순서로 봅니다.</p>
  {cards}
  <p class="note">브랜드 로고 · 제품 포장 사진은 상표권 · 저작권 문제로 넣지 않고, 브랜드명 표기와 조합 도식으로 대신했습니다. 사진은 Unsplash 무료 이미지로 실제 제품 · 게시물이 아닌 분위기 참고용입니다. 수치는 회사 발표 · 언론 보도 기준이며, 개별 인스타그램 게시물은 직접 확인하지 못했습니다.</p>
  <h4 class="h4">6가지 사례에서 뽑은 공통 공식</h4>
  <table><tr><th style="width:170px">공식</th><th>사례</th><th style="width:230px">씨파이브 적용</th></tr>
  <tr><td class="k">① 조합에 이름 붙이기</td><td>짜파구리, 꾸덕 까르보, 마라 투움바</td><td>우승 조합에 팀 이름을 붙여 ‘손님 레시피’로 판매(09장)</td></tr>
  <tr><td class="k">② 회사가 레시피 공식화</td><td>농심 11개 언어 영상, 세븐일레븐 공식 아레인지</td><td>테이블 QR에 ‘이달의 추천 조합’ 영상 · 카드</td></tr>
  <tr><td class="k">③ SNS 레시피 → 상품화</td><td>마이셰프 사리곰탕 파스타, 앵그리 짜파구리</td><td>월간 우승 조합을 시즌 키트로 정식 출시(C5 포장)</td></tr>
  <tr><td class="k">④ 숏폼 한 편의 힘</td><td>까르보 불닭 1억 뷰</td><td>C3 포토 스팟에 세로 영상 촬영 각도 · 조명 고정</td></tr>
  <tr><td class="k">⑤ 베이스 + 토핑 · 소스</td><td>국물라볶이 + 떡 · 반숙란, 마라 소스 변주</td><td>키트를 ‘베이스 + 토핑 · 소스’로 설계(부록 B)</td></tr>
  <tr><td class="k">⑥ 브랜드가 손님에게 응답</td><td>삼양이 1억 뷰 영상 가족을 직접 방문</td><td>손님 게시물에 매장 계정이 답글 · 리그램, 명예의 벽</td></tr></table>
  <div class="box"><b>정리</b> 손님이 조합을 만들고 이름을 붙여 올리면, 씨파이브는 그 조합을 <b class="g">메뉴 → 시즌 키트 → 포장 상품</b>으로 키웁니다. SNS 사례가 보여 준 ‘놀이 → 확산 → 상품화’ 흐름을 매장 하나에서 매주 돌리는 구조입니다.</div>
</div><aside class="rail"><div class="rt">근거 데이터</div>
<div class="card"><h3>SNS 조합의 파급력</h3><div class="kpis"><div class="kpi"><div class="v g">20.5만</div><div class="l">#꿀조합 게시물</div><div class="s">인스타그램, 보도 기준</div></div><div class="kpi"><div class="v">1억 뷰</div><div class="l">불닭 까르보 영상</div><div class="s">TikTok</div></div><div class="kpi"><div class="v">600만 개</div><div class="l">국물라볶이</div><div class="s">4개월여 누적</div></div><div class="kpi"><div class="v">2배+</div><div class="l">짜파게티 해외 매출</div><div class="s">2020년 2월</div></div></div><div class="src"><span class="prs">보도</span> 더팩트 · 코리아헤럴드 · 데일리안 · 뉴데일리</div></div>
<div class="card"><h3>삼양식품 성장 (불닭)</h3><ul class="rl"><li>분기 영업이익이 전년 대비 3배 이상</li><li>미국 매출 3년 새 8배, 4억 달러+</li><li>매출의 약 80%가 불닭 한 브랜드 — 쏠림 위험</li></ul><div class="src"><span class="prs">보도</span> Sherwood News · Korea Herald · Korea JoongAng Daily</div></div>
</aside></div>
</section>
'''
e=s.index('</section>',s.index('<section id="sB">'))+len('</section>')
s=s[:e]+sec+s[e:]
s=s.replace('<a href="#sB"><b>B</b>요리별 밀키트 사례</a>','<a href="#sB"><b>B</b>요리별 밀키트 사례</a>\n  <a href="#sC"><b>C</b>SNS 조합 요리 사례</a>',1)
links=' · '.join(f'<a href="{u}">{t}</a>' for t,u in [
 ('짜파구리 글로벌 열풍(데일리안)','https://www.dailian.co.kr/news/view/870237/'),('짜파게티 해외 매출(뉴데일리)','https://biz.newdaily.co.kr/site/data/html/2020/03/18/2020031800087.amp.html'),('Buldak CEO 인터뷰(Korea Herald)','https://www.koreaherald.com/article/10732338'),('삼양 이익 3배(Sherwood News)','https://sherwood.news/business/profits-up-more-than-3x-at-korean-noodle-maker-thanks-to-tiktok/'),('불닭 쏠림(Korea JoongAng Daily)','https://www.koreajoongangdaily.com/business/buldak-ramen-has-faith-in-becoming-the-bible-of-spice-amid-global-success/12714654'),
 ('SNS 꿀조합 레시피 상품화(더팩트)','https://news.tf.co.kr/read/economy/2377023.htm'),('마라 메뉴 확산(세계일보)','https://www.segye.com/newsView/20261005501289'),('セブン 아레인지 레시피(BAILA)','https://baila.hpplus.jp/36674'),('蒙古タンメン中本 아레인지(ヨムーノ)','https://yomuno.jp/posts/111663')])
s=s.replace('<footer>\n  <b>출처</b> · ','<footer>\n  <b>출처</b> · '+links+' · ',1)
s=s.replace('기획서 v3.1 ·','기획서 v3.2 ·')
open(dst,'w').write(s); print('ok',len(s))
