# -*- coding: utf-8 -*-
"""12.17 용도 융합 특집(첫 게재): 흐름 지도 1쪽 + 카드 2쪽. gen_1217.py 안에서 exec."""
import sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from fusion_library import USES8, UC, FX, FX2
exec(pathlib.Path(__file__).with_name("fusion_lib.py").read_text(encoding="utf-8"))

# 흐름 지도: 8×8 위삼각 행렬
pairs = {}
for c in FX + FX2:
    a, b = c[1]
    i, j = sorted((USES8.index(a), USES8.index(b)))
    pairs.setdefault((i, j), []).append(c[0])
hd = "".join(f"<th>{u}</th>" for u in USES8)
body = ""
for i, u in enumerate(USES8):
    tds = ""
    for j in range(len(USES8)):
        if j < i:
            tds += '<td class="x"></td>'
        else:
            v = pairs.get((i, j))
            tds += f'<td class="{"on" if v else ""}">{"<br>".join(v) if v else ""}</td>'
    body += f"<tr><th>{u}</th>{tds}</tr>"

EXT = [
 ("① 열", "폐열·냉열을 쓰는 쪽에 판다", "DC·마트 냉동·아이스링크가 버리는 열 → 수영장·온실·급탕. AI 서버의 액체냉각으로 배출 온도가 올라가 활용처가 넓어졌다.", "F01·02·03·04·05·16"),
 ("② 전력", "전기를 만들고, 저장하고, 나눈다", "지붕 태양광·ESS·비상 발전을 이웃 용도와 공유. 분산에너지특별법으로 지역 내 직거래 길이 열렸다.", "F07·08·10·14"),
 ("③ 시간", "같은 면적을 하루에 여러 번 판다", "주차장은 새벽 배송, 체육관은 오전 재활. 공실과 낮은 가동률이 문제인 자산일수록 효과가 크다.", "F10·13"),
 ("④ 공간", "위·아래를 다른 용도에 내준다", "기피시설은 지하로, 상부는 공원·주택으로. 공중권이 도심의 새 택지다.", "F06·09·11"),
 ("⑤ 사람", "한 사람의 하루 동선을 묶는다", "출근길 부모 돌봄, 환승길 검진. 고객을 공유하면 임차인 신용과 체류 시간이 함께 오른다.", "F12·15"),
]
ext = "".join(f'<div class="dv"><h5>{a} — {b}</h5><p class="d1">{c}</p><p class="d3"><b>아이디어</b>{d}</p></div>' for a, b, c, d in EXT)

P.append(f'''<section class="page"><header><div class="num">05<small>Fusion Map</small></div><h2>한 용도가 버리는 것이 다른 용도의 원료가 된다.<br>열·전력·시간·공간·사람, 다섯 가지를 주고받으면<br>두 발주처를 하나의 사업으로 묶을 수 있다.</h2></header>
<div class="cols"><div class="col l"><h4 class="h4">용도 융합의 다섯 가지 교환</h4>{ext}</div>
<div class="col r"><h4 class="h4">용도 × 용도 융합 지도 (F번호 = 다음 두 쪽의 아이디어)</h4><table class="fxm"><thead><tr><th></th>{hd}</tr></thead><tbody>{body}</tbody></table>
<div class="dvx"><b>성사 조건 5가지</b> ① 거리 — 열은 멀리 못 간다(배관 1km 안팎이 경제적) ② 온도 — 저온 폐열은 수영장·온실·바닥난방에 맞다 ③ 시간 — 공급과 수요의 하루·계절 패턴이 맞물려야 한다(안 맞으면 축열) ④ 계약 — 장기 공급계약과 백업 설비가 대주(貸主)를 설득한다 ⑤ 인허가 — 열 판매(집단에너지사업법)·복합 용도의 소방·피난 구획.</div>
<div class="dvx"><b>수주 대응</b> 융합 제안은 설계안이 아니라 ‘두 발주처의 매칭안’이다. 한쪽(예: DC 사업자)의 비용 문제와 다른 쪽(예: 지자체 수영장)의 운영비 문제를 한 장의 수지표로 보여 주고, 첫 미팅에 양쪽을 함께 부른다.</div></div></div>
<footer><span></span><span>{FOOT} · §P§</span></footer></section>''')

P.append(f'''<section class="page"><header><div class="num">06<small>Fusion Ideas Ⅰ</small></div><h2>열과 전력을 나누는 여덟 가지 융합.<br>데이터센터는 ‘전기를 먹는 시설’에서<br>‘열을 파는 이웃’이 된다.</h2></header>
<div class="fxg">{"".join(fx_card(c) for c in FX)}</div>
<footer><span>사례는 공개 보도·자료 기준 요약이며 원문 대조 전(C). 온도·거리 값은 일반적인 설계 범위.</span><span>{FOOT} · §P§</span></footer></section>''')

P.append(f'''<section class="page"><header><div class="num">07<small>Fusion Ideas Ⅱ</small></div><h2>공간·시간·사람을 나누는 여덟 가지 융합.<br>비어 있는 층, 비어 있는 시간,<br>흩어진 동선이 새 사업이 된다.</h2></header>
<div class="fxg">{"".join(fx_card(c) for c in FX2)}</div>
<footer><span>사례는 공개 보도·자료 기준 요약이며 원문 대조 전(C).</span><span>{FOOT} · §P§</span></footer></section>''')
