# -*- coding: utf-8 -*-
"""데이터 기사 브리핑 2026.12.26(토) 생성기. gen.py 공통 함수 + 용도 융합 고정 섹션."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
src = pathlib.Path(__file__).with_name("gen.py").read_text(encoding="utf-8")
exec(src[:src.index("P = []  # pages")])
from content_1226 import KX, IDEAS
exec(pathlib.Path(__file__).with_name("fusion_lib.py").read_text(encoding="utf-8"))
from fusion_library import FX_1226
OUT = pathlib.Path(__file__).with_name("briefing_2026-12-26.html")
FOOT = "데이터 기사 브리핑 2026.12.26 · 2027 라이프스타일 리포트 부속 자료"
KWS = {"01": ["마이크로 리스크"], "02": ["팹 쏠림 수주"], "03": ["로컬 프라임"]}
LEFT = set(); BRIEF = set()
KR = "korea.kr/briefing/pressReleaseView.do?newsId="


def bars_f(rows, maxv, unit="%", nd=2, sign=True):
    """소수 자릿수(와 부호)를 고정해 표시하는 막대."""
    out = []
    for label, v, color in rows:
        w = min(100, max(2, abs(v) / maxv * 100))
        txt = (("+" if v > 0 else "") if sign else "") + ("−" if v < 0 else "") + f"{abs(v):.{nd}f}{unit}"
        out.append(f'<div class="bar"><span class="bl">{e(label)}</span><span class="bt"><i style="width:{w:.1f}%;background:{color}"></i></span><span class="bv" style="color:{color}">{txt}</span></div>')
    return "".join(out)
P = []
P.append(f'''<section class="page cover"><div class="cv">
<p class="eyebrow">DATA NEWS BRIEFING · 2026.12.26 (토)</p>
<h1>오늘의 경제 데이터 기사로 읽는<br>뉴 트렌드와 설계 아이디어</h1>
<p class="lead">연휴 사이의 숫자 셋 — <b>개인사업자 연체율이 처음 1%를 넘었고</b>, <b>건설 계약은 28% 늘었지만 반도체 공장과 대형사로 쏠렸으며</b>, <b>지방에서도 도시 안의 1등 입지만 따로 간다</b>. <b>오늘의 일감은 팹 배후와 지방 핵심지</b> — 작은 가게는 버티게, 큰 일감은 팹 주변에서. 01~03은 뉴스·키워드·설계 아이디어, 04는 용도 융합.</p>
<div class="cvk"><div><b>1.16%</b><span>01 개인사업자 대출 연체율<br>통계 작성 후 첫 1% 돌파</span></div>
<div><b>+91.7%</b><span>02 3분기 산업설비 계약<br>전체 77.1조 원(+28.4%)</span></div>
<div><b>1.7배</b><span>03 대구 수성구 아파트값<br>대구 평균 대비</span></div>
<div><b>F81~88</b><span>오늘의 용도 융합 8개<br>신규 키워드 3 · 설계 아이디어 {sum(len(v) for v in IDEAS.values())}</span></div></div>
<p class="author">작성 · 희림종합건축사사무소 개발사업본부</p>
<p class="note">작성 기준: 성탄 연휴로 12월 25일(금) 09:00 ~ 26일(토) 09:00(한국 시각)에 새로 공표된 통계가 없어, 12.24 12:00 공표분 중 전날 판에 넣지 못한 2건과 12.22~26 경제신문 기사로 썼다. 키워드는 작성자가 데이터에서 만든 예측 용어다(C).<br>
등급: <b>A</b> 공표 원문 직접 확인 · <b>B</b> 언론 보도로 확인(원문 미대조) · <b>C</b> 작성자 해석·계산 · <b>참고</b> 이전 공표·경제신문 기사</p>
</div><footer><span></span><span>{FOOT} · §P§</span></footer></section>''')

P.append(page("01", "Self-employed Debt", "개인사업자 연체율이 처음 1%를 넘었다.<br>매출 3천만 원 미만은 2.45%로 뛰고<br>10억 원 이상은 오히려 내렸다.",
 '국가데이터처 「2025년 일자리행정통계 개인사업자 부채(잠정)」 · 공표 2026.12.24.(목) 12:00 ' + grade("B"),
 article("파이낸셜뉴스", "2026.12.24.", "작년 개인사업자 연체율 1.16%로 역대 최고…첫 1% 돌파", "fnnews.com/news/202612240952280276", "디지털타임스 · 뉴데일리 · 재경일보 12.24. · 국가데이터처 사이트는 이 환경에서 열리지 않아 보도 대조")
 + '<div class="sum"><h4>기사 요약</h4><p>요약</p></div>'
 + '<div class="chart"><h4>2025년 말 개인사업자 대출 연체율 (%)</h4>' + bars_f([("대출 1천만 원 미만", 3.01, "#ec3d8c"), ("매출 3천만 원 미만", 2.45, "#ec3d8c"), ("건설업", 2.08, "#7b3fd0"), ("29세 이하", 1.32, "#7b3fd0"), ("전체", 1.16, "#1c1f4a"), ("전체(2024)", 0.97, "#9aa3b5"), ("매출 10억 원 이상", 0.24, "#9aa3b5")], maxv=3.2, nd=2, sign=False) + '</div>',
 kpis([("1.16%", "연체율(첫 1% 돌파)"), ("+0.19%p", "전년 대비"), ("2.45%", "매출 3천만 원 미만"), ("1.79억", "평균 대출(−0.2%)")])
 + keyword("마이크로 리스크", "Micro Risk", "2027~2028", "●●●○", "", ["연체율 1.16%", "영세 2.45%", "대형 0.24%"], "", tag="NEW KEYWORD"),
 "보도 대조(B): 파이낸셜뉴스·디지털타임스·뉴데일리·재경일보 · 2025년 말 기준 잠정치 · 연체는 원리금 3개월 이상 미상환, 잔액 기준", 0))

P.append(page("02", "Construction Contracts", "3분기 건설 계약은 28% 늘었다.<br>그러나 반도체 공장과 대형사에 쏠렸다.<br>공공과 토목은 줄었다.",
 '국토교통부 「2026년 3분기 건설공사 계약액」 · 공표 2026.12.24.(목) ' + grade("B"),
 article("데일리한국", "2026.12.24.", "3분기 건설공사 계약액 전년比 28%↑…반도체·주택이 끌어올려", "daily.hankooki.com/news/articleView.html?idxno=1438816", "한국아이닷컴 · 대한전문건설신문 · 토목신문 · 현대경제 12.24.")
 + '<div class="sum"><h4>기사 요약</h4><p>요약</p></div>'
 + '<div class="chart"><h4>3분기 건설공사 계약액 증감률 (전년 동기 대비, %)</h4>' + bars_f([("산업설비(반도체)", 91.7, "#7b3fd0"), ("상위 50개사", 62.3, "#7b3fd0"), ("민간", 37.8, "#7b3fd0"), ("수도권", 36.2, "#1c1f4a"), ("전체", 28.4, "#1c1f4a"), ("비수도권", 19.5, "#1c1f4a"), ("공공", -5.6, "#ec3d8c"), ("조경", -19.6, "#ec3d8c"), ("순수토목", -32.1, "#ec3d8c")], maxv=95, nd=1) + '</div>',
 kpis([("77.1조", "3분기 계약(+28.4%)"), ("+91.7%", "산업설비"), ("+62.3%", "상위 50개사"), ("−5.6%", "공공")])
 + keyword("팹 쏠림 수주", "Fab-centric Orders", "2027~2029", "●●●●", "", ["산업설비 +91.7%", "상위 50 +62.3%", "공공 −5.6%"], "", tag="NEW KEYWORD"),
 "보도 대조(B): 데일리한국·한국아이닷컴·대한전문건설신문·토목신문 · 대상은 KISCON에 통보된 1억 원 이상 원도급공사 · 최고치(2022년 2분기 82.7조) 대비 93% 수준", 0))

P.append(page("03", "Local Prime", "지방에서도 도시 안의 1등 입지는 따로 간다.<br>수성구는 대구 평균의 1.7배다.<br>연말 분양도 핵심지 하나로 승부한다.",
 '리얼투데이 분석(한국부동산원 11월 자료) · 보도 2026.12.22. / 12월 다섯째 주 분양캘린더 · 보도 2026.12.26. ' + grade("참고"),
 article("브릿지경제", "2026.12.22.", "지방도 ‘똘똘한 한 채’…같은 도시서 아파트값 2억원 이상 차이", "viva100.com/article/20261222500479", "데일리안 12.24. · 분양캘린더: 서플 · 네이트(연합) 12.26.")
 + '<div class="sum"><h4>기사 요약</h4><p>요약</p></div>'
 + '<div class="chart"><h4>도시 평균 대비 1위 구 아파트값 (초과율, %)</h4>' + bars_f([("대구 수성구", 72.8, "#7b3fd0"), ("창원 성산구", 36.6, "#7b3fd0"), ("청주 흥덕구", 33.6, "#7b3fd0")], maxv=75, nd=1) + '</div>',
 kpis([("5.56억", "수성구 평균 매매가"), ("1.7배", "대구 평균 대비"), ("+36.6%", "창원 성산구"), ("3,432", "연말 마지막 주 분양(가구)")])
 + keyword("로컬 프라임", "Local Prime", "2027~2028", "●●●○", "", ["수성구 1.7배", "성산 +36.6%", "흥덕 +33.6%"], "", tag="NEW KEYWORD"),
 "참고: 리얼투데이 분석 보도(브릿지경제·데일리안) · 11월 평균 매매가 기준 · 수성구 초과율 72.8%는 5억 5,609만 ÷ 3억 2,182만으로 작성자 계산(C) · 분양 3,432가구는 수도권 5단지 1,698·지방 5단지 1,734", 0))

P.append(fusion_daily_page("04", "작은 가게는 나눠 쓰고, 팹 주변은 묶는다.<br>데이터센터 열이 근로자 수영장을 데우고,<br>공실 상가가 동네 스튜디오가 된다.", FX_1226,
 "용도 융합(고정 섹션) · 번호는 누적(F01~F80은 12.17~25, 특집 포함) · 수치는 각 장 참조, 아이디어 자체는 C", FOOT))
exec(pathlib.Path(__file__).with_name("layout.py").read_text(encoding="utf-8"))
P = compact(reorder(P))
P = [pg.replace("§P§", str(i + 1)) for i, pg in enumerate(P)]
CSS = pathlib.Path(__file__).with_name("style.css").read_text(encoding="utf-8")
OUT.write_text(f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>오늘의 경제 데이터 기사로 읽는 뉴 트렌드와 설계 아이디어 · 2026.12.26</title><style>{CSS}</style></head><body>{"".join(P)}</body></html>', encoding="utf-8")
print("pages:", len(P), OUT)
