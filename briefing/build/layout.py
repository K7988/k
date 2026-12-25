# -*- coding: utf-8 -*-
"""페이지 순서 규칙(2026.12.25~): 표지 → 기사(뉴스) → 시사점 → 개발·융합 → 부록(근거 자료).

- 00 Index 장은 없앤다(표지가 오늘의 주요 뉴스를 대신한다).
- Σ Director's View는 뉴스 다음, 부동산 개발 장 앞에 둔다.
- Keyword Map과 Sources는 맨 뒤 '부록 A·B'로 보낸다. 읽지 않아도 본문이 이해되도록.
gen_MMDD.py의 꼬리에서 `P = reorder(P)`로 호출한다.
"""
import re


def reorder(P):
    cover, rest = P[0], P[1:]
    rest = [p for p in rest if "<small>Index</small>" not in p]
    dv = [p for p in rest if "Director's View" in p]
    rest = [p for p in rest if p not in dv]
    apx = [p for p in rest if "<small>Keyword Map</small>" in p or "<small>Sources" in p]
    rest = [p for p in rest if p not in apx]
    i = next((k for k, p in enumerate(rest) if "<small>Development" in p), len(rest))
    rest[i:i] = dv
    out = []
    for p in apx:
        p = re.sub(r'<div class="num">[^<]*<small>Keyword Map</small>', '<div class="num">A<small>부록 · 근거 자료</small>', p)
        p = re.sub(r'<div class="num">[^<]*<small>Sources[^<]*</small>', '<div class="num">B<small>부록 · 출처</small>', p)
        out.append(p)
    return [cover] + rest + out


def compact(P):
    """모바일 데일리(2026.12.25~): 표지 + 뉴스 기사 장 + 용도 융합만 남긴다.

    - 경제신문 표·Σ 시사점·부동산 개발·부록(키워드 지도·출처)은 싣지 않는다.
      (경제신문 기사는 계속 찾아서 기사 장의 근거로 쓰고, 출처는 기사 장 각주에 남는다.)
    - 기사 장: 긴 '기사 요약' 문단과 키워드 카드의 '통섭' 줄을 지운다 → 제목·숫자·차트·키워드·설계 아이디어만.
    - 융합 카드: '근거·사례'와 '조건' 줄을 지우고 설명과 '수주'만 남긴다.
    """
    cover, rest = P[0], P[1:]
    arts = [p for p in rest if '<div class="sum">' in p]
    fus = [p for p in rest if "<small>Fusion" in p]
    out = [cover]
    for p in arts:
        p = re.sub(r'<div class="sum">.*?</p></div>', "", p, flags=re.S)
        p = re.sub(r'<p class="kin">.*?</p>', "", p, flags=re.S)
        out.append(p)
    n = len(arts) + 1
    for p in fus:
        p = re.sub(r'<p class="fm"><b>근거</b>.*?</p>', "", p, flags=re.S)
        p = re.sub(r'<p class="fm fc">.*?</p>', "", p, flags=re.S)
        p = re.sub(r'<div class="num">[^<]*<small>', f'<div class="num">{n:02d}<small>', p, count=1)
        out.append(p)
    return recolor(out)


def recolor(P):
    """마젠타 절제(2026.12.25~): 차트에서 핑크는 '감소·하락(음수)' 값에만 쓴다. 나머지 핑크 막대는 퍼플로."""
    def fix(m):
        bar = m.group(0)
        neg = re.search(r'class="bv"[^>]*>−', bar)
        col = "#ec3d8c" if neg else None
        if not neg:
            bar = bar.replace("#ec3d8c", "#7b3fd0")
        else:
            bar = re.sub(r"#[0-9a-fA-F]{6}", col, bar)
        return bar
    return [re.sub(r'<div class="bar">.*?</span></div>', fix, p, flags=re.S) for p in P]
