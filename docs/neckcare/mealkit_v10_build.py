import sys,base64,io,re
from PIL import Image
D='/tmp/claude-0/s/469348410141/scratchpad/dlimg/hi/'
def img(pid,w=900,crop=None):
    im=Image.open(D+pid+'.jpg').convert('RGB')
    if crop:
        W,H=im.size; r=crop; 
        if W/H>r: nw=int(H*r); im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
        else: nh=int(W/r); im=im.crop((0,(H-nh)//2,W,(H-nh)//2+nh))
    im.thumbnail((w,w*2)); b=io.BytesIO(); im.save(b,'JPEG',quality=72,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def fig(pid,cap,crop=1.6,w=900):
    return f'<figure class="ph"><img src="{img(pid,w,crop)}" alt="{cap}"><figcaption>{cap}</figcaption></figure>'
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert a in s, a[:60]; s=s.replace(a,b,cnt)
# titles
rep('<title>밀키트 술집 사업 기획 초안</title>','<title>밀키트 술집 사업기획서 — 안주랩</title>')
rep('BUSINESS PLANNING DRAFT · MEAL-KIT PUB','BUSINESS PLAN · MEAL-KIT PUB')
rep('<h1>밀키트 술집 사업 기획<small>','<h1>밀키트 술집 사업기획서<small>')
rep('사업 기획의 틀로 정리한 초안입니다.','시장 · 경쟁 · 수익성 · 투자 · 출점 · 확장 계획까지 정리한 사업기획서입니다.')
rep('초안 v0.7 ·','기획서 v1.0 ·')
rep('<span class="tag">초안</span>','<span class="tag">예시</span>')
# css
rep('.mini{margin-top:8px}','''.mini{margin-top:8px}
.hero{position:relative;margin:-8px 0 30px;height:300px;overflow:hidden}
.hero img{width:100%;height:100%;object-fit:cover;filter:saturate(.9)}
.hero .cap{position:absolute;left:0;bottom:0;right:0;padding:22px 28px 18px;background:linear-gradient(transparent,rgba(27,42,47,.85));color:#fff}
.hero .cap b{display:block;font-family:'Noto Sans KR';font-weight:900;font-size:26px;line-height:1.3}
.hero .cap span{font-size:12.5px;opacity:.85}
figure.ph{margin:12px 0}
figure.ph img{width:100%;display:block}
figure.ph figcaption,.pcap{font-size:11px;color:var(--mute);margin-top:4px}
.prow{display:grid;gap:8px;margin:12px 0}
.prow.c2{grid-template-columns:1fr 1fr}.prow.c3{grid-template-columns:repeat(3,1fr)}.prow.c5{grid-template-columns:repeat(5,1fr)}
.prow figure.ph{margin:0}
.step5 figcaption{font-size:11.5px;color:var(--ink);text-align:center}
.step5 figcaption b{display:block;font-family:'Noto Sans KR';font-size:14px;color:var(--green)}
.map{border:1px solid var(--hair);margin:10px 0 4px}''')
# hero
hero=f'''<div class="hero"><img src="{img('1528605248644-14dd04022da1',1400,1400/300)}" alt="함께 모여 술자리를 즐기는 사람들"><div class="cap"><b>집처럼 합리적이고, 술집처럼 즐겁게.</b><span>밀키트를 고르고 · 테이블에서 직접 굽고 · 사진으로 남기고 · 집으로 가져가는 술자리 (사진은 분위기 참고 이미지)</span></div></div>
'''
rep('</header>\n','</header>\n'+hero)
# 01 photo
rep('<p>마음에 든 안주는 같은 키트를 포장해','<div class="prow c2">'+fig('1556909114-f6e7ad7d3136','함께 만드는 재미 — 요리가 술자리의 놀이가 됩니다',1.5)+fig('1551218808-94e220e084d2','손질 · 계량은 중앙 주방에서 — 손님은 굽고 볶기만',1.5)+'</div>\n  <p>마음에 든 안주는 같은 키트를 포장해')
# 03 photo
rep('<p>정리하면 소비자는','<div class="prow c2">'+fig('1576867757603-05b134ebc379','먹기 전에 찍는 문화 — 결과물이 곧 홍보물',1.6)+fig('1547592180-85f173990554','밀키트 품질 향상 — 손질된 재료를 조리만',1.6)+'</div>\n  <p>정리하면 소비자는')
# 05 step photos
steps=[('1516594798947-e65505dbb29d','고르고','키트 쇼케이스'),('1632558610168-8377309e34c7','굽고','테이블 조리 10분'),('1530062845289-9109b2c9c868','찍고','포토 테이블'),('1514933651103-005eec06c04b','마시고','셀프 주류 · 탭'),('1547592180-85f173990554','가져가고','같은 키트 포장')]
row='<div class="prow c5 step5">'+''.join(f'<figure class="ph"><img src="{img(p,420,0.85)}" alt="{a}"><figcaption><b>{a}</b>{b}</figcaption></figure>' for p,a,b in steps)+'</div><p class="pcap">사진은 공간 · 경험의 분위기를 보여 주는 참고 이미지이며 실제 매장 사진이 아닙니다 (Unsplash).</p>'
rep('  <table>\n    <tr><th style="width:120px">구성</th><th>내용</th></tr>',row+'\n  <table>\n    <tr><th style="width:120px">구성</th><th>내용</th></tr>')
rep('  <table>\n    <tr><th style="width:120px">메뉴 축</th>','<div class="prow c3">'+fig('1555939594-58d7cb561ad1','시그니처 예: 모둠 꼬치 그릴',1.3,500)+fig('1590301157890-4810ed352733','한식 안주 키트 구성 예',1.3,500)+fig('1563245372-f21724e3856d' if False else '1543007630-9710e4a00a20','셀프 주류 바 분위기 예',1.3,500)+'</div>\n  <table>\n    <tr><th style="width:120px">메뉴 축</th>')
# 11 launch photo
rep('<h4 class="h4">론칭 일정','<div class="prow c2">'+fig('1555396273-367ea4eb4db5','1호점 공간 분위기 참고 — 따뜻한 조명 · 우드 · 개방형 동선',1.7)+fig('1632558610168-8377309e34c7','팝업 테스트의 핵심 장면 — 손님이 10분 조리를 즐기는가',1.7)+'</div>\n  <h4 class="h4">론칭 일정')
# 12 maps
seoul=open('/tmp/claude-0/s/469348410141/scratchpad/nc/map_seoul.svg').read(); gw=open('/tmp/claude-0/s/469348410141/scratchpad/nc/map_gwanak.svg').read()
recs=[('1','<b class="g">관악 · 서울대입구 · 샤로수길</b>','관악구는 1인 가구 비율이 서울 자치구 중 가장 높은 곳으로 보도(약 63~64%). 대학생 · 사회초년생 밀집, 2호선, 골목 음식 상권이 이미 형성. 임대료 중간','<b class="g">1호점</b>'),
('2','<b class="g">마포 · 망원 · 합정</b>','2030 소모임 · SNS 노출이 강한 생활권. 홍대 메인보다 임대료 부담이 낮고 망원시장 · 주거지와 맞닿음','1호점 대안 · 2호점'),
('3','광진 · 건대입구','대학가 + 2 · 7호선 환승, 주점 수요가 큼. 대신 가성비 주점 경쟁이 치열','2호점'),
('4','영등포 · 문래','직장인 + 감성 골목 상권, 임대료 중간. 퇴근 후 2~4인 수요','3호점'),
('5','성동 · 성수','SNS 화제성 최고 · 브랜드 노출 효과 큼. 임대료 높아 수익보다 홍보용','확장기 플래그십'),
('✕','강남역 · 홍대 메인','임대료 · 권리금 과다, 대형 주점 · 프랜차이즈 밀집 → 08장 민감도상 가장 불리','비추천')]
mapblk=f'''
  <h4 class="h4">서울 추천 출점 지도</h4>
  <div class="map">{seoul}</div>
{''.join([])}
  <table><tr><th style="width:40px">순위</th><th style="width:190px">상권</th><th>추천 이유</th><th style="width:120px">역할</th></tr>{''.join(f'<tr><td class="k">{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a,b,c,d in recs)}</table>
  <p class="note">1인 가구 비율은 언론 보도 수치(기준 시점 상이)로, 자치구별 공식 값은 KOSIS 인구주택총조사에서 확인이 필요합니다. 임대료 수준은 정성 판단이며 한국부동산원 상업용부동산 임대동향조사(소규모 상가)로 검증합니다.</p>
  <h4 class="h4">1순위 상세: 서울대입구역 · 샤로수길 일대</h4>
  <div class="map">{gw}</div>
  <div class="trend">
    <div><h4>왜 이 구역인가</h4><p style="font-size:12.5px;margin:0">역에서 도보 5~7분 안의 골목 1층은 큰길보다 임대료가 낮으면서, 샤로수길을 찾는 2030 유동 인구를 그대로 받습니다. 원룸 · 오피스텔 주거지와 가까워 포장 키트 수요도 기대할 수 있습니다.</p></div>
    <div><h4>현장 실사 체크리스트</h4><ul style="font-size:12.5px;margin-left:16px;color:var(--sub)"><li>평일 · 주말 저녁 7~10시 유동 인구 · 연령대</li><li>반경 300m 주점 수와 객단가</li><li>배기 덕트 · 전기 용량 · 소방 설비 가능 여부</li><li>1층 임대료 · 보증금 · 권리금 시세 (중개사 3곳 이상)</li></ul></div>
  </div>
'''
rep('<h4 class="h4">상권 유형별 적합도',mapblk+'\n  <h4 class="h4">상권 유형별 적합도')
rep('<div class="msg">1호점은 번화가가 아니라 <b class="g">2030 · 1인 가구가 많은 생활권 상권의 1층</b>입니다.<br>임대료는 이 사업에서 가장 민감한 비용입니다.</div>','<div class="msg">1순위는 <b class="g">관악 서울대입구 · 샤로수길</b>, 대안은 <b class="g">마포 망원 · 합정</b>입니다.<br>2030 · 1인 가구가 많은 생활권 골목 1층에서 임대료를 낮춰 시작합니다.</div>')
# sources
rep('<br>\n  공식 통계는 검색 요약 기준이며',' · <a href="https://news.tf.co.kr/read/life/2196796.htm">관악구 1인 가구 보도(더팩트)</a> · <a href="https://m.go.seoul.co.kr/news/publicnews/seoul_local/news_seoul/2026/08/19/20260819021005?cp=go">관악구 1인 가구 64%(서울신문)</a><br>\n  지도 © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> (ODbL) · 사진: <a href="https://unsplash.com">Unsplash</a> (분위기 참고 이미지, 실제 매장 아님)<br>\n  공식 통계는 검색 요약 기준이며')
open(dst,'w').write(s)
print(len(s)//1024,'KB')
