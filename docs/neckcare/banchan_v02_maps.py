import sys,json,math,base64,io
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
N='/tmp/claude-0/s/469348410141/scratchpad/nc/'
M='#D6246E'; INK='#1B2A2F'; G='#7F8A88'; DG='#5E6866'
F='font-family="IBM Plex Sans KR, sans-serif"'
meta=json.load(open(N+'bc_mapmeta.json'))
def b64(fn,q=78):
    im=Image.open(N+fn).convert('RGB'); b=io.BytesIO(); im.save(b,'JPEG',quality=q,optimize=True); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def px(m,lat,lon):
    n=2**m['z']; x=(lon+180)/360*n; y=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
    return (x-m['x0'])*256,(y-m['y0'])*256
m=meta['seoul']; W,H=m['w'],m['h']
cands=[(1,'송파 헬리오시티','가락 · 송파역',37.4975,127.1075,'9,510세대 단일 단지',True),
       (2,'강동 고덕 · 상일','고덕그라시움 외',37.5555,127.1545,'재건축 대단지 밀집',False),
       (3,'강서 마곡','마곡지구',37.5600,126.8300,'공공주택 1.1만 세대 + 업무지구',False),
       (4,'관악 봉천 · 신림','서울대입구 · 신림역',37.4825,126.9420,'1인 가구 비율 서울 최고',False)]
avoid=[('강남역',37.4979,127.0276),('홍대입구',37.5572,126.9245)]
o=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}><image href="{b64("bc_map_seoul.jpg")}" width="{W}" height="{H}"/>'
o+=f'<rect width="{W}" height="{H}" fill="#fff" opacity=".18"/>'
lab={1:(14,-30),2:(-250,-34),3:(16,-30),4:(-40,44)}
for n,nm,sub,la,lo,desc,top in cands:
    x,y=px(m,la,lo); c=M if top else INK; r=26 if top else 20
    o+=f'<circle cx="{x}" cy="{y}" r="{r+14}" fill="{c}" opacity=".18"/><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><text x="{x}" y="{y+7}" font-size="{20 if top else 17}" font-weight="700" text-anchor="middle" fill="#fff">{n}</text>'
    dx,dy=lab[n]; tx,ty=x+dx+(r if dx>0 else 0),y+dy
    o+=f'<rect x="{tx-6}" y="{ty-22}" width="{max(len(nm),len(desc)*0.62)*16+16}" height="52" fill="#fff" opacity=".92"/><text x="{tx}" y="{ty}" font-size="19" font-weight="700" fill="{c}">{nm}</text><text x="{tx}" y="{ty+22}" font-size="13.5" fill="{DG}">{desc}</text>'
for nm,la,lo in avoid:
    x,y=px(m,la,lo)
    o+=f'<g stroke="{G}" stroke-width="5"><line x1="{x-11}" y1="{y-11}" x2="{x+11}" y2="{y+11}"/><line x1="{x+11}" y1="{y-11}" x2="{x-11}" y2="{y+11}"/></g><text x="{x+16}" y="{y+6}" font-size="14" fill="{DG}">{nm} (비추천)</text>'
o+=f'<rect x="12" y="{H-46}" width="420" height="34" fill="#fff" opacity=".92"/><circle cx="30" cy="{H-29}" r="9" fill="{M}"/><text x="46" y="{H-24}" font-size="13.5" fill="{INK}">1호점 1순위</text><circle cx="150" cy="{H-29}" r="9" fill="{INK}"/><text x="166" y="{H-24}" font-size="13.5" fill="{INK}">후보</text><text x="222" y="{H-24}" font-size="13.5" fill="{DG}">✕ 역세권 발달상권 (비추천)</text>'
o+='</svg>'
mapA=o
m=meta['helio']; W,H=m['w'],m['h']
o=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}><image href="{b64("bc_map_helio.jpg")}" width="{W}" height="{H}"/>'
sx,sy=705,238
o+=f'<circle cx="{sx}" cy="{sy}" r="158" fill="{M}" fill-opacity=".08" stroke="{M}" stroke-width="2.5" stroke-dasharray="8 6"/>'
o+=f'<rect x="{sx+20}" y="{sy+120}" width="230" height="26" fill="#fff" opacity=".92"/><text x="{sx+30}" y="{sy+138}" font-size="14" fill="{M}" font-weight="700">송파역 반경 300m (도보 약 4분)</text>'
# 퇴근 동선 arrows from station into complex
o+=f'<path d="M{sx-10} {sy+8} C 640 280, 560 300, 470 340" stroke="{INK}" stroke-width="5" fill="none" stroke-dasharray="2 10" stroke-linecap="round"/><path d="M478 330 l-14 12 l18 4" stroke="{INK}" stroke-width="4" fill="none"/>'
o+=f'<rect x="380" y="372" width="170" height="26" fill="#fff" opacity=".92"/><text x="390" y="390" font-size="14" font-weight="700" fill="{INK}">퇴근 동선 (역 → 단지)</text>'
o+=f'<circle cx="672" cy="262" r="30" fill="{M}"/><text x="672" y="270" font-size="22" font-weight="700" text-anchor="middle" fill="#fff">A</text>'
o+=f'<circle cx="560" cy="438" r="24" fill="{INK}"/><text x="560" y="445" font-size="19" font-weight="700" text-anchor="middle" fill="#fff">B</text>'
o+=f'<rect x="16" y="16" width="470" height="80" fill="#fff" opacity=".94"/><text x="30" y="44" font-size="16" font-weight="700" fill="{M}">A  송파역 출구 → 단지 진입로 1층 상가</text><text x="30" y="72" font-size="15" font-weight="700" fill="{INK}">B  단지 남측 양재대로변 상가 (대안)</text>'
o+='</svg>'
mapB=o
tbl=f'''<h4 class="h4">추천 출점 지도 — 서울</h4>
  {mapA}
  <p class="note">지도는 상권의 대략적인 위치를 표시한 것이며 특정 점포가 아닙니다. 순위는 세대 수 · 가구 특성 · 퇴근 동선을 기준으로 한 정성 평가입니다.</p>
  <table style="font-size:12.5px"><tr><th style="width:30px">순위</th><th style="width:150px">후보</th><th>근거</th><th>주의</th></tr>
  <tr><td class="k" style="color:{M}">1</td><td class="k" style="color:{M}">송파 헬리오시티 (가락동)</td><td>단일 단지 9,510세대(2018.12 사용승인) — 한 단지만으로 정기 고객 풀 확보, 송파역(8호선) 퇴근 동선이 단지로 바로 이어짐</td><td>단지 내 상가 · 가락시장 반찬 경쟁, 상가 임대료 확인</td></tr>
  <tr><td class="k">2</td><td class="k">강동 고덕 · 상일</td><td>고덕그라시움(4,932세대, 2019) 등 재건축 대단지가 모여 있는 30~40대 가족 주거지</td><td>신축 단지 상가 공실 · 임대료 편차</td></tr>
  <tr><td class="k">3</td><td class="k">강서 마곡</td><td>마곡 공공주택 15개 단지 11,244세대 입주 + 업무지구 직장인 퇴근 수요</td><td>마곡역 발달상권은 반찬가게 폐업률 10.5%(2025) — 역 앞보다 단지 쪽 골목으로</td></tr>
  <tr><td class="k">4</td><td class="k">관악 봉천 · 신림</td><td>1인 가구 비율 서울 최고(약 64%, 보도) — 1~2인 소포장 수요 (B 유형)</td><td>객단가 낮음, 정기 구독보다 단품 위주</td></tr>
  <tr><td class="k">✕</td><td class="k">강남역 · 홍대입구</td><td>유동 인구는 많지만 주거 고객이 적고 임대료가 높음 (C 유형)</td><td>비추천</td></tr></table>
  <h4 class="h4">1호점 1순위 상세 — 송파 헬리오시티 · 송파역</h4>
  {mapB}
  <div class="trend"><div><p><b class="g">왜 A 지점인가</b> 송파역에서 내린 퇴근 인구가 단지로 들어가는 길목입니다. ‘3시 주문 → 퇴근길 픽업’ 컨셉은 역과 집 사이 1분 거리에서 가장 잘 작동합니다.</p></div>
  <div><p><b>계약 전 현장 확인</b> ① 평일 18~20시 A · B 지점 보행량 ② 단지 내 상가 · 가락시장 반찬 가격 ③ 10~15평 1층 임대료(월 250만 원 이하 목표) ④ 단지 커뮤니티 운영 방식(예약 테스트 홍보 채널)</p></div></div>
  <p class="note">지도 © OpenStreetMap contributors. 세대 수는 언론 · 서울시 자료 기준이며, 후보 지점은 지도상 예시로 실제 공실 여부는 확인하지 않았습니다.</p>
'''
anchor='  <ul class="pts"><li><strong>점포 조건</strong>'
assert anchor in s; s=s.replace(anchor,tbl+anchor,1)
s=s.replace('1호점은 <b class="g">맞벌이 대단지 · 1인 가구 밀집 주거지의 퇴근 동선 1층</b>에 냅니다.','1호점은 <b class="g">맞벌이 대단지 · 1인 가구 밀집 주거지의 퇴근 동선 1층</b>에 냅니다. 1순위는 <b class="g">송파 헬리오시티(9,510세대) · 송파역</b> 길목입니다.')
s=s.replace('<tr><td class="k" style="color:#D6246E">A. 신축 대단지 앞 상가</td><td>맞벌이 30~40대 밀집, 퇴근 동선 고정, 정기 구독에 유리</td>','<tr><td class="k" style="color:#D6246E">A. 신축 대단지 앞 상가</td><td>맞벌이 30~40대 밀집, 퇴근 동선 고정, 정기 구독에 유리 (예: 헬리오시티 · 고덕 · 마곡)</td>')
# rail card
rc='<div class="card"><h3>후보 단지 규모</h3><div class="kpis"><div class="kpi"><div class="v g">9,510</div><div class="l">헬리오시티 세대</div><div class="s">2018.12</div></div><div class="kpi"><div class="v">4,932</div><div class="l">고덕그라시움 세대</div><div class="s">2019</div></div><div class="kpi"><div class="v">11,244</div><div class="l">마곡 공공주택 입주</div><div class="s">15개 단지</div></div></div><div class="src"><span class="prs">보도</span> 한국경제 · <span class="ofc">공식</span> 서울시 주택 누리집</div></div>'
i=s.index('<section id="s7">'); j=s.index('</aside>',i); s=s[:j]+rc+s[j:]
links=' · '.join(f'<a href="{u}">{t}</a>' for t,u in [('헬리오시티 9,510가구(한국경제)','https://www.hankyung.com/amp/201904015926O'),('마곡 공동주택(서울시)','https://news.seoul.go.kr/citybuild/archives/5897'),('고덕그라시움 세대 수','https://xn--989a00af8jnslv3dba.com/wiki/고덕그라시움')])
s=s.replace('<footer>\n  <b>출처</b> · ','<footer>\n  <b>출처</b> · '+links+' · ',1)
s=s.replace('사진: <a href="https://unsplash.com">Unsplash</a>','지도 © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> (ODbL) · 사진: <a href="https://unsplash.com">Unsplash</a>')
assert '기획서 v0.1 ·' in s; s=s.replace('기획서 v0.1 ·','기획서 v0.2 ·')
open(dst,'w').write(s); print('ok')
