# -*- coding: utf-8 -*-
"""용도 융합 고정 섹션 빌더. 날짜별 gen_*.py 안에서 exec한 뒤 사용(P, FOOT 필요)."""
from fusion_library import USES8, UC, ALL

def fx_card(c):
    n, us, ex, t, flow, kw, case, biz, chk = c
    tags = "".join(f'<span class="ut {UC[u]}">{u}</span>' for u in us)
    return (f'<div class="fx"><div class="fxh"><span class="fxn">{n}</span>{tags}<span class="fxe">{ex}</span></div>'
            f'<h5>{t}</h5><p class="ff">{flow}</p>'
            f'<p class="fm"><b>근거</b>{kw} · <b>사례</b>{case}</p>'
            f'<p class="fm"><b>수주</b>{biz}</p><p class="fm fc"><b>조건</b>{chk}</p></div>')



def fusion_matrix(cards):
    pairs = {}
    for c in cards:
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
    return f'<table class="fxm"><thead><tr><th></th>{hd}</tr></thead><tbody>{body}</tbody></table>'


def fusion_daily_page(num, title, cards, foot, pagefoot):
    """매일 고정 섹션: 오늘의 융합 아이디어 4~8개(카드) 1쪽."""
    return (f'<section class="page"><header><div class="num">{num}<small>Fusion of the Day</small></div><h2>{title}</h2></header>'
            f'<div class="fxg">{"".join(fx_card(c) for c in cards)}</div>'
            f'<footer><span>{foot}</span><span>{pagefoot} · §P§</span></footer></section>')
