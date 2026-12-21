INK,WHITE,LIGHT,FOG,CG,LG,GREEN,PLUM='#1B2A2F','#FFFFFF','#F1F2F2','#E3E6E6','#7F8A88','#CDD3D2','#17704F','#6A2563'
def rgb(h): h=h.lstrip('#'); return ' · '.join(str(int(h[i:i+2],16)) for i in (0,2,4))
SW=[('잉크','INK',INK,'글자 · 구조선 · 표 머리선','본문 전체',True),
    ('포레스트 그린','FOREST',GREEN,'결론 · 넥케어 · 권장안','4~5곳',True),
    ('딥 플럼','PLUM',PLUM,'경고 · 효과 미확인 · 위반','3곳 이내',True),
    ('차트 그레이','CHART GRAY',CG,'비교 대상 · 기준 · 범주 1','제한 없음',True),
    ('라이트 차트','LIGHT CHART',LG,'범주 2 · 보조 데이터','제한 없음',False),
    ('포그 그레이','FOG',FOG,'하단 결론 띠','페이지당 1',False),
    ('라이트 그레이','LIGHT',LIGHT,'해석 박스 · 표 줄무늬','페이지당 1~2',False),
    ('흰색','WHITE',WHITE,'본문 바탕','기본',False)]
def sw(nm,en,hx,role,lim,dark):
    return f'''<div class="sw"><div class="chip" style="background:{hx}"><span style="color:{'#fff' if dark else INK}">{en}</span></div>
<div class="nm">{nm}</div><div class="hx">{hx} <i>RGB {rgb(hx)}</i></div><div class="rl">{role}</div><div class="lm">페이지당 <b>{lim}</b></div></div>'''
def t(x,y,s,sz=9,c=INK,a='start',w=400): return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{w}">{s}</text>'
def bars(good):
    vals=[42,30,56,36,24]; b=''
    cols=[CG,CG,GREEN,LG,PLUM] if good else ['#d6246e','#b8952f',GREEN,'#2f5f9e','#8246AF']
    for i,v in enumerate(vals): b+=f'<rect x="{14+i*30}" y="{70-v}" width="20" height="{v}" fill="{cols[i]}"/>'
    b+=f'<line x1="8" y1="70" x2="164" y2="70" stroke="{INK}" stroke-width="0.8"/>'
    if good: b+=t(84,10,'넥케어',8,GREEN,'middle',700)+t(134,40,'경고',8,PLUM,'middle',700)
    return f'<svg viewBox="0 0 170 76" width="100%">{b}</svg>'
def page_map():
    b=f'<rect x="1" y="1" width="238" height="158" fill="#fff" stroke="{INK}" stroke-width="0.8"/>'
    b+=f'<rect x="10" y="9" width="3" height="18" fill="{GREEN}"/><rect x="17" y="11" width="120" height="5" fill="{INK}"/><rect x="17" y="20" width="90" height="4" fill="{INK}"/>'
    for k,(h,c) in enumerate([(22,CG),(16,LG),(30,GREEN),(18,CG)]): b+=f'<rect x="{14+k*16}" y="{72-h}" width="10" height="{h}" fill="{c}"/>'
    b+=f'<line x1="124" y1="38" x2="228" y2="38" stroke="{INK}" stroke-width="1.2"/>'+''.join(f'<line x1="124" y1="{46+k*7}" x2="228" y2="{46+k*7}" stroke="#DAD9D2"/>' for k in range(4))
    b+=f'<rect x="130" y="54" width="30" height="3" fill="{PLUM}"/>'
    b+=f'<line x1="10" y1="80" x2="230" y2="80" stroke="{INK}" stroke-width="0.6"/>'
    b+=''.join(f'<rect x="10" y="{86+k*7}" width="{120 if k<3 else 80}" height="3" fill="#C9CFCE"/>' for k in range(4))
    b+=f'<rect x="150" y="85" width="80" height="30" fill="{LIGHT}"/><rect x="150" y="85" width="2" height="30" fill="{GREEN}"/>'
    b+=f'<rect x="10" y="124" width="220" height="26" fill="{FOG}"/><rect x="10" y="124" width="220" height="2" fill="{GREEN}"/><rect x="16" y="132" width="50" height="4" fill="{GREEN}"/>'
    L=[(18,'① 메시지 선'),(42,'② 핵심 1개'),(64,'③ 경고'),(100,'④ 해석 박스'),(138,'⑤ 결론 띠')]
    for i,(y,l) in enumerate(L): b+=t(246,y+3,l,8.5,INK,'start',700)
    for x1,y1,yl in [(13,18,18),(62,44,42),(160,55,64),(190,100,100),(230,137,138)]:
        b+=f'<line x1="{x1}" y1="{y1}" x2="242" y2="{yl}" stroke="{CG}" stroke-width="0.5" stroke-dasharray="2 2"/>'
    return f'<svg viewBox="0 0 310 160" width="100%">{b}</svg>'
BG=[('그레이','#F1F2F2','외부 발표 · 기관 제출 · 투자 심사','기본'),('그레이지','#F0F0ED','내부 검토 · 파트너 미팅',''),('아이보리','#F4F2EC','브랜드 소개서 · 카탈로그','')]
css=f'''@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;900&family=IBM+Plex+Sans+KR:wght@300;400;600&display=swap');
@page{{size:A4 landscape;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'IBM Plex Sans KR',sans-serif;color:{INK}}}
.page{{width:297mm;height:210mm;padding:11mm 14mm 0;position:relative;overflow:hidden;background:#fff}}
.kick{{font-family:'Noto Sans KR';font-weight:700;font-size:7pt;letter-spacing:2.4pt;color:{GREEN}}}
.hd{{display:grid;grid-template-columns:1fr 92mm;align-items:end;border-bottom:1.2pt solid {INK};padding-bottom:3mm;margin-bottom:5mm}}
h1{{font-family:'Noto Sans KR';font-weight:900;font-size:22pt;line-height:1.15;margin-top:1.5mm}}
.lead{{font-size:7.8pt;line-height:1.6;color:#3A4648;border-left:2pt solid {GREEN};padding-left:3mm}}
.grid{{display:grid;grid-template-columns:1fr 86mm;gap:8mm}}
.st{{font-family:'Noto Sans KR';font-weight:700;font-size:8.6pt;margin-bottom:2.4mm}}.st:before{{content:'';display:inline-block;width:2.2mm;height:2.2mm;background:{GREEN};margin-right:1.8mm}}
.sws{{display:grid;grid-template-columns:repeat(4,1fr);gap:3.2mm 4mm}}
.chip{{height:17mm;border:0.5pt solid {LG};display:flex;align-items:flex-end;padding:1.4mm 2mm}}.chip span{{font-size:5.8pt;letter-spacing:1.2pt;font-weight:600}}
.nm{{font-family:'Noto Sans KR';font-weight:700;font-size:8.6pt;margin-top:1.6mm}}.hx{{font-size:7pt;font-weight:600}}.hx i{{font-style:normal;font-weight:400;color:#5E6866;margin-left:1mm}}
.rl{{font-size:6.9pt;color:#3A4648;margin-top:0.6mm}}.lm{{font-size:6.6pt;color:#5E6866}}.lm b{{color:{INK}}}
.ratio{{display:flex;height:5mm;margin-top:4mm;border:0.5pt solid {LG}}}.ratio div{{font-size:6pt;font-weight:600;padding:1mm 1.4mm;white-space:nowrap;overflow:hidden}}
.rnote{{font-size:6.4pt;color:#5E6866;margin-top:1.2mm}}
.dd{{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:1mm}}.dd .lb{{font-size:7pt;font-weight:700;margin-bottom:1mm}}
.dd .cap{{font-size:6.4pt;color:#5E6866;margin-top:0.6mm;line-height:1.45}}
.bgs{{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm}}.bg{{border:0.5pt solid {LG};padding:2.4mm;height:20mm}}.bg b{{font-family:'Noto Sans KR';font-size:7.8pt}}.bg div{{font-size:6.3pt;color:#3A4648;margin-top:0.6mm;line-height:1.4}}
.rules{{position:absolute;left:14mm;right:14mm;bottom:10mm;background:{FOG};border-top:2pt solid {GREEN};padding:2.6mm 4mm;display:grid;grid-template-columns:repeat(4,1fr);gap:5mm}}
.rules div{{font-size:6.9pt;line-height:1.5;color:#3A4648}}.rules b{{display:block;font-family:'Noto Sans KR';font-size:8pt;color:{GREEN};margin-bottom:0.6mm}}
.ft{{position:absolute;bottom:4mm;left:0;right:0;text-align:center;font-size:6pt;color:{CG}}}
.sec{{margin-top:4.5mm}}'''
ratio=[('잉크 55%',INK,55,'#fff'),('흰색 22%',WHITE,22,INK),('라이트 8%',LIGHT,8,INK),('포그 5%',FOG,5,INK),('그린 5%',GREEN,5,'#fff'),('4%',CG,4,'#fff'),('',PLUM,1,'#fff')]
html=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>넥케어 보고서 색 팔레트 가이드</title><style>{css}</style></head><body><section class="page">
<div class="hd"><div><div class="kick">COLOR PALETTE GUIDE · FOREST EDITORIAL GRAY</div><h1>넥케어 보고서 색 팔레트</h1></div>
<div class="lead">색은 장식이 아니라 신호입니다. 바탕과 구조는 잉크 · 흰색 · 회색이 맡고, <b style="color:{GREEN}">그린은 결론</b>, <b style="color:{PLUM}">플럼은 경고</b>에만 씁니다. 범주 구분은 색을 늘리지 않고 회색 농도로 합니다.</div></div>
<div class="grid"><div>
<div class="st">팔레트 8색</div><div class="sws">{''.join(sw(*s) for s in SW)}</div>
<div class="sec"><div class="st">면적 비율</div>
<div class="ratio">{''.join(f'<div style="width:{p}%;background:{c};color:{tc}">{l}</div>' for l,c,p,tc in ratio)}</div>
<div class="rnote">잉크 · 흰색 · 회색 계열이 90% 이상. 그린과 플럼을 합쳐도 6% 수준을 넘지 않게 운용합니다. (오른쪽 끝 1% = 플럼)</div></div>
</div><div>
<div class="st">색이 들어가는 자리</div>{page_map()}
<div class="sec"><div class="st">차트 색 쓰기</div><div class="dd">
<div><div class="lb" style="color:{GREEN}">DO</div>{bars(True)}<div class="cap">비교는 회색 농도, 핵심 1개만 그린, 경고 1개만 플럼</div></div>
<div><div class="lb" style="color:{PLUM}">DON'T</div>{bars(False)}<div class="cap">범주마다 다른 색 — 무엇이 핵심인지 보이지 않음</div></div></div></div>
<div class="sec"><div class="st">문서 성격별 박스 바탕</div><div class="bgs">{''.join(f'<div class="bg" style="background:{hx}"><b>{n}</b> <span style="font-size:6.2pt;color:#5E6866">{hx}</span><div>{d}</div></div>' for n,hx,d,_ in BG)}</div></div>
</div></div>
<div class="rules">
<div><b>① 그린 = 결론</b>메시지 옆 선, 핵심 데이터 1개, 큰 숫자, 결론 띠. 페이지당 4~5곳.</div>
<div><b>② 플럼 = 경고</b>효과 미확인 · 위반 · 반증 데이터. 차트 1개 + 표 문구 2개 이내.</div>
<div><b>③ 범주는 회색 농도</b>A · B · C 구분은 차트 그레이 · 라이트 차트로. 세 번째 색을 들이지 않습니다.</div>
<div><b>④ 큰 면적은 옅게</b>단계 · 면적 도형은 라이트 그레이 + 선. 해당 칸만 진하게. 표 머리행은 채우지 않습니다.</div></div>
<div class="ft">넥케어 보고서 색 팔레트 가이드 · v1.0 · 2026. 12</div></section></body></html>'''
open('/tmp/claude-0/s/469348410141/scratchpad/nc/palette.html','w').write(html); print('ok')
