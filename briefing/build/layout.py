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
