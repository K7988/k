import sys,re
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
M='#D6246E'; INK='#1B2A2F'; G='#7F8A88'; LG='#CDD3D2'; DG='#5E6866'
F='font-family="IBM Plex Sans KR, sans-serif"'
def sec(n):
    a=s.index(f'<section id="s{n}">'); b=s.index('</section>',a); return a,b
def edit(n,pairs):
    global s
    a,b=sec(n); t=s[a:b]
    for old,new in pairs:
        assert old in t,(n,old[:50]); t=t.replace(old,new)
    s=s[:a]+t+s[b:]
def svgs_replace(n,repl):  # repl: {index: newsvg}
    global s
    a,b=sec(n); t=s[a:b]; parts=re.split(r'(<svg.*?</svg>)',t,flags=re.S); k=0
    for i,p in enumerate(parts):
        if p.startswith('<svg'):
            if k in repl: parts[i]=repl[k]
            k+=1
    s=s[:a]+''.join(parts)+s[b:]
def vbars(items,ymin,ymax,W=300,H=190,unit=''):
    L,T,B=10,18,34; ph=H-T-B; bw=(W-2*L)/len(items)
    Y=lambda v:T+ph*(ymax-v)/(ymax-ymin)
    o=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}><line x1="{L}" y1="{Y(0):.0f}" x2="{W-L}" y2="{Y(0):.0f}" stroke="{INK}"/>'
    for i,(lab,v,c) in enumerate(items):
        x=L+i*bw+bw*.22; w=bw*.56; y0,y1=sorted((Y(0),Y(v)))
        o+=f'<rect x="{x:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{max(y1-y0,1):.0f}" fill="{c}"/>'
        ty=Y(v)-5 if v>=0 else Y(v)+13
        o+=f'<text x="{x+w/2:.0f}" y="{ty:.0f}" font-size="12" font-weight="700" text-anchor="middle" fill="{M if c==M else INK}">{v:,}{unit}</text><text x="{x+w/2:.0f}" y="{H-12}" font-size="11" text-anchor="middle" fill="{DG}">{lab}</text>'
    return o+'</svg>'
def hbars(items,vmax,W=340,lw=110,unit='',fmt='{:,}'):
    rh=26; H=len(items)*rh+6; span=W-lw-70
    o=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}>'
    for i,(lab,v,c) in enumerate(items):
        y=i*rh; w=max(v,0)/vmax*span
        o+=f'<text x="{lw-6}" y="{y+16}" font-size="11" text-anchor="end" fill="{INK}">{lab}</text><rect x="{lw}" y="{y+5}" width="{w:.0f}" height="15" fill="{c}"/><text x="{lw+w+5:.0f}" y="{y+16}" font-size="11" font-weight="700" fill="{M if c==M else INK}">{fmt.format(v)}{unit}</text>'
    return o+'</svg>'
def grouped(data,ymin,ymax,W=330,H=200):
    L,T,B=10,20,48; ph=H-T-B; gw=(W-2*L)/len(data); Y=lambda v:T+ph*(ymax-v)/(ymax-ymin)
    o=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}><line x1="{L}" y1="{Y(0):.0f}" x2="{W-L}" y2="{Y(0):.0f}" stroke="{INK}"/>'
    for i,(lab,a,b) in enumerate(data):
        for j,(v,c) in enumerate(((a,G),(b,M))):
            x=L+i*gw+gw*.14+j*gw*.37; w=gw*.33; y0,y1=sorted((Y(0),Y(v)))
            o+=f'<rect x="{x:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{max(y1-y0,1):.0f}" fill="{c}"/><text x="{x+w/2:.0f}" y="{Y(v)-4:.0f}" font-size="10.5" font-weight="700" text-anchor="middle" fill="{c if c==M else INK}">{v:,}</text>'
        o+=f'<text x="{L+i*gw+gw/2:.0f}" y="{H-30}" font-size="11" text-anchor="middle" fill="{DG}">{lab}</text>'
    o+=f'<rect x="{L+20}" y="{H-16}" width="10" height="10" fill="{G}"/><text x="{L+34}" y="{H-7}" font-size="10.5" fill="{INK}">A 현재 (키트가격 포함)</text><rect x="{L+175}" y="{H-16}" width="10" height="10" fill="{M}"/><text x="{L+189}" y="{H-7}" font-size="10.5" fill="{INK}">B 이용료 모델</text>'
    return o+'</svg>'

# ---------- s11 수익성
edit(11,[
 ('월 매출 약 4,260만 원, 영업이익 약 330만 원(7.7%).<br>손익분기는 하루 약 52명','월 매출 약 4,260만 원, 영업이익 약 610만 원(14.2%).<br>손익분기는 하루 약 44명'),
 ('월 1,140만 원 — 매니저 1 + 키트 준비 · 홀 3명 환산, 4대보험 포함 (셰프 없음)','월 860만 원 — 정규 2명(매니저 1 · 홀 1) + 파트타임(금 · 토 저녁 · 휴무 대체), 4대보험 · 주휴수당 포함 (셰프 없음, 05장 인력 운영표)'),
 ('<td style="text-align:right">1,140</td><td style="text-align:right">1,140</td><td style="text-align:right">1,140</td>','<td style="text-align:right">860</td><td style="text-align:right">860</td><td style="text-align:right">860</td>'),
 ('<b class="p">−227 (−7.1%)</b></td><td style="text-align:right"><b class="g">327 (7.7%)</b></td><td style="text-align:right"><b>1,036 (18.4%)</b>','<b>53 (1.7%)</b></td><td style="text-align:right"><b class="g">607 (14.2%)</b></td><td style="text-align:right"><b>1,316 (23.4%)</b>'),
 ('<td style="text-align:right">회수 불가</td><td style="text-align:right">약 22개월</td><td style="text-align:right">약 9개월</td>','<td style="text-align:right">약 52개월</td><td style="text-align:right">약 14개월</td><td style="text-align:right">약 7개월</td>'),
 ('손익분기 ≈ 하루 52명 (월 매출 약 3,700만 원).','손익분기 ≈ 하루 44명 (월 매출 약 3,130만 원). 인건비 1,140만 원(정규 4명분) 가정 때는 52명이었습니다.'),
 ('손님 수 감소만 적자로 이어집니다.','어느 한 조건이 나빠져도 흑자는 유지되지만, 손님 수와 객단가가 가장 민감합니다.'),
 ('<td style="text-align:right">327만 원</td><td style="text-align:right">7.7%</td><td>—</td>','<td style="text-align:right">607만 원</td><td style="text-align:right">14.2%</td><td>—</td>'),
 ('<td style="text-align:right"><b class="p">−5만 원</b></td><td style="text-align:right">−0.1%</td><td>손익분기 아래로 — 가장 민감</td>','<td style="text-align:right"><b class="p">275만 원</b></td><td style="text-align:right">7.6%</td><td>이익이 절반 이하로 — 가장 민감</td>'),
 ('<td style="text-align:right">106만 원</td><td style="text-align:right">2.8%</td>','<td style="text-align:right">226만 원</td><td style="text-align:right">5.9%</td>'),
 ('<td style="text-align:right">114만 원</td><td style="text-align:right">2.7%</td>','<td style="text-align:right">394만 원</td><td style="text-align:right">9.2%</td>'),
 ('<td style="text-align:right">99만 원</td><td style="text-align:right">2.3%</td><td>‘셰프 없는 주방’이 무너지면 이익 대부분 소멸</td>','<td style="text-align:right">435만 원</td><td style="text-align:right">10.2%</td><td>바쁜 날 파트타임을 늘려도 흑자 유지</td>'),
 ('<td style="text-align:right">102만 원</td><td style="text-align:right">2.4%</td>','<td style="text-align:right">382만 원</td><td style="text-align:right">9.0%</td>'),
 ('<li>인건비 절감으로 재료 + 인건비 비중은 외식업 평균(71.6%)보다 낮은 66.2%지만, 객단가를 낮춘 만큼 <b class="g">이익률은 평균과 비슷한 수준</b>입니다. 모델의 강점은 ‘고이익’이 아니라 ‘낮은 가격에도 평균 이익’입니다.</li>',
  '<li>손님이 직접 가져와 요리하고 매장은 정리 · 설거지만 맡으므로, 재료 + 인건비 비중이 외식업 평균(71.6%)보다 크게 낮은 <b class="g">59.7%</b>입니다. 객단가를 낮추고도 이익률(14.2%)이 외식업 평균(8.7%)보다 높습니다.</li><li>다만 이 구조는 <b class="g">셀프 동선이 잘 작동할 때만</b> 성립합니다. QR 주문 · 셀프 주류 냉장고 · 업소용 식기세척기가 홀 일을 줄여 주지 못하면 파트타임이 늘어 인건비 가정이 무너집니다.</li>'),
 ('<li>보수 시나리오에서는 적자입니다. 오픈 초기 3~6개월 운영자금과, 하루 50명 이상을 끌어올 SNS · 상권 전략이 사업의 성패를 가릅니다.</li>','<li>보수 시나리오(하루 45명)는 손익분기 바로 위로, 이익이 거의 남지 않습니다. 오픈 초기 3~6개월 운영자금과, 하루 50명 이상을 끌어올 SNS · 상권 전략이 사업의 성패를 가립니다.</li>'),
 ('기본 시나리오 영업이익은 327만 → 436만 원, 손익분기는 52명 → 49명으로 좋아집니다.','기본 시나리오 영업이익은 607만 → 716만 원, 손익분기는 44명 → 42명으로 좋아집니다.'),
 ('<td>327만 원 (7.7%)</td><td><b class="g">436만 원 (9.9%)</b></td>','<td>607만 원 (14.2%)</td><td><b class="g">716만 원 (16.2%)</b></td>'),
 ('<td>52명</td><td><b class="g">49명</b></td>','<td>44명</td><td><b class="g">42명</b></td>'),
 ('<td>약 22개월</td><td>약 18개월</td>','<td>약 14개월</td><td>약 12개월</td>'),
 ('<td style="text-align:right">319만 원</td><td style="text-align:right">7.6%</td><td>손님이 5% 줄어도 A 모델 수준 유지</td>','<td style="text-align:right">599만 원</td><td style="text-align:right">14.3%</td><td>손님이 5% 줄어도 A 모델 수준 유지</td>'),
 ('<b class="g">528만 원</b></td><td style="text-align:right">11.4%</td>','<b class="g">808만 원</b></td><td style="text-align:right">17.5%</td>'),
 ('<div class="v">52명</div><div class="l">A 모델</div>','<div class="v">44명</div><div class="l">A 모델</div>'),
 ('<div class="v g">49명</div><div class="l">B 모델</div>','<div class="v g">42명</div><div class="l">B 모델</div>'),
])
cost=f'''<svg viewBox="0 0 330 200" width="100%" {F}>
<text x="0" y="16" font-size="11.5" fill="{INK}">일반음식점 평균</text><rect x="0" y="24" width="{71.6/80*320:.0f}" height="22" fill="{G}"/><text x="{71.6/80*320-6:.0f}" y="40" font-size="11.5" font-weight="700" text-anchor="end" fill="#fff">재료 + 인건비 71.6%</text>
<text x="0" y="74" font-size="11.5" fill="{INK}">씨파이브 기본 (인건비 860만 원)</text><rect x="0" y="82" width="{39.5/80*320:.0f}" height="22" fill="{DG}"/><text x="6" y="98" font-size="11" font-weight="700" fill="#fff">재료 39.5%</text><rect x="{39.5/80*320:.0f}" y="82" width="{20.2/80*320:.0f}" height="22" fill="{M}"/><text x="{39.5/80*320+4:.0f}" y="98" font-size="11" font-weight="700" fill="#fff">인건비 20.2%</text><text x="{59.7/80*320+6:.0f}" y="98" font-size="12" font-weight="700" fill="{M}">59.7%</text>
<text x="0" y="136" font-size="11.5" fill="{INK}">영업이익률: 외식업 평균 8.7% (2024) vs 기본 <tspan font-weight="700" fill="{M}">14.2%</tspan></text>
<text x="0" y="158" font-size="10" fill="{DG}">평균은 업종 전체 · 일반음식점 기준이며 주점업만의 값이 아님</text></svg>'''
sens=hbars([('기본',607,M),('손님 −15%',275,G),('객단가 −10%',226,G),('원가율 +5%p',394,G),('인건비 +20%',435,G),('임차료 +50%',382,G)],700,W=620,lw=120,unit='만 원')
svgs_replace(11,{0:vbars([('보수 45명',53,G),('기본 60명',607,M),('낙관 80명',1316,G)],0,1450),1:cost,2:sens,
 3:grouped([('보수 45명',53,134),('기본 60명',607,716),('낙관 80명',1316,1460)],0,1600),
 5:hbars([('외식업 평균 (2024)',8.7,G),('씨파이브 A 모델',14.2,DG),('씨파이브 B 모델',16.2,M)],20,W=300,lw=120,unit='%',fmt='{}')})

# ---------- s12 투자
cash={'보수':284.3,'기본':865.7,'낙관':1610.1}; ramp=[-300,-150,0]; P=15000
ser={}; rec={}
for k,c in cash.items():
    cum=0; out=[]; r=None
    for t in range(1,61):
        cf=ramp[t-1] if t<=3 else c
        sh=0.8 if cum<P else 0.5
        cum+=max(cf,0)*sh; out.append(cum)
        if r is None and cum>=P: r=t
    ser[k]=out; rec[k]=r
print({k:(rec[k],round(ser[k][-1])) for k in ser})
W,H,L,Tp=620,250,50,16; pw,ph=W-L-20,H-Tp-40; ymax=60000
X=lambda m:L+m/60*pw; Y=lambda v:Tp+ph-min(v,ymax)/ymax*ph
lc=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}>'
for v in range(0,60001,10000):
    lc+=f'<line x1="{L}" y1="{Y(v):.1f}" x2="{L+pw}" y2="{Y(v):.1f}" stroke="{INK if v==0 else "#DAD9D2"}"/><text x="{L-6}" y="{Y(v)+4:.1f}" font-size="10" text-anchor="end" fill="{DG}">{v//10000 if v else 0}{"억" if v else ""}</text>'
for m in (12,24,36,48,60):
    lc+=f'<text x="{X(m):.1f}" y="{Tp+ph+16}" font-size="10" text-anchor="middle" fill="{DG}">{m}개월</text>'
lc+=f'<line x1="{L}" y1="{Y(P):.1f}" x2="{L+pw}" y2="{Y(P):.1f}" stroke="{INK}" stroke-dasharray="5 4"/><text x="{L+4}" y="{Y(P)-5:.1f}" font-size="10.5" fill="{INK}" font-weight="700">투자 원금 1억 5,000만 원</text>'
for k,c,wd in [('보수',LG,2),('낙관',G,2),('기본',M,3)]:
    pts=' '.join(f'{X(i+1):.1f},{Y(v):.1f}' for i,v in enumerate(ser[k]))
    lc+=f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{wd}"/>'
    lc+=f'<text x="{X(60)-4:.1f}" y="{Y(ser[k][-1])-6:.1f}" font-size="11" text-anchor="end" font-weight="700" fill="{c if k!="보수" else DG}">{k} {ser[k][-1]/10000:.1f}억</text>'
    if rec[k]: lc+=f'<circle cx="{X(rec[k]):.1f}" cy="{Y(P):.1f}" r="5" fill="{c}"/><text x="{X(rec[k]):.1f}" y="{Y(P)+16:.1f}" font-size="10" text-anchor="middle" fill="{c}" font-weight="700">{rec[k]}개월</text>'
lc+='</svg>'
svgs_replace(12,{0:lc})
edit(12,[
 ('기본 시나리오에서 약 36개월, 낙관 시 약 18개월에 원금이 돌아옵니다.','기본 시나리오에서 약 25개월, 낙관 시 약 15개월에 원금이 돌아옵니다.'),
 ('기본 시나리오는 약 36개월, 낙관은 약 18개월에 원금 회수, 보수(하루 45명)는 5년 안에 회수하지 못합니다.','기본 시나리오는 약 25개월, 낙관은 약 15개월에 원금 회수, 보수(하루 45명)는 5년 동안 원금의 약 86%만 돌아옵니다. 인건비는 정규 2명 + 파트타임(월 860만 원) 기준입니다.'),
 ('<td><b>회수 불가</b></td><td>196만 원</td><td>0.01배</td>','<td><b>5년 내 미회수</b></td><td>12,964만 원</td><td>0.86배</td>'),
 ('<td>약 36개월</td><td>22,491만 원</td><td>1.50배</td>','<td>약 25개월</td><td>30,386만 원</td><td>2.03배</td>'),
 ('<td>약 18개월</td><td>43,893만 원</td><td>2.93배</td>','<td>약 15개월</td><td>51,684만 원</td><td>3.45배</td>'),
 ('<div class="v g">약 36개월</div>','<div class="v g">약 25개월</div>'),('5년 1.50배','5년 2.03배'),
 ('<div class="v">약 18개월</div>','<div class="v">약 15개월</div>'),('5년 2.93배','5년 3.45배'),
 ('<div class="v">회수 불가</div>','<div class="v">미회수</div>'),('5년 0.01배','5년 0.86배'),
])
edit(9,[('12개월 차 손익분기(하루 49~52명) 도달','12개월 차 손익분기(하루 42~44명) 도달')])
edit(14,[('기본 시나리오 약 36개월 (12장)','기본 시나리오 약 25개월 (12장)')])

# ---------- s5 인력 운영
staff=f'''
  <h4 class="h4">인력 운영: 정규 2명 + 파트타임 <span class="tag">가정</span></h4>
  <p>손님이 키트를 직접 가져와 요리하므로 주방 인력이 없습니다. 매장 일은 <b>결제 · 포장, 쇼케이스 · 주류 냉장고 채우기, 테이블 정리 · 설거지, 조리 안전 확인</b>으로 줄어듭니다. 다만 하루 9시간 · 월 26일 영업은 정규직 2명의 근무 시간(1인 월 약 173시간)으로 다 메울 수 없고, 금 · 토 저녁에는 40석이 동시에 차서 철판 설거지와 테이블 회전이 몰립니다. 그래서 <b class="g">정규 2명 + 피크 · 휴무 대체 파트타임</b>으로 운영합니다.</p>
  <table><tr><th style="width:110px">인력</th><th>주요 업무</th><th style="width:150px">근무</th><th style="width:110px;text-align:right">월 비용</th></tr>
  <tr><td class="k">매니저</td><td>오픈 · 마감, 키트 입고 · 재고 · 폐기 관리, 결제 · 정산, 조리 안전 확인</td><td>주 5~6일</td><td style="text-align:right">약 400만 원</td></tr>
  <tr><td class="k">정규 홀</td><td>키트 안내, 테이블 정리 · 설거지, 주류 냉장고 보충, 포장</td><td>주 40시간</td><td style="text-align:right">약 265만 원</td></tr>
  <tr><td class="k">파트타임</td><td>금 · 토 저녁 피크 지원, 정규직 휴무일 대체</td><td>월 약 140시간</td><td style="text-align:right">약 195만 원</td></tr>
  <tr><td class="k"><b>합계</b></td><td colspan="2">4대보험 · 퇴직금 · 주휴수당 포함, 시급 1.1만 원 기준</td><td style="text-align:right"><b class="g">약 860만 원</b></td></tr></table>
  <div class="box"><b>2명 운영이 가능하려면</b><ul style="margin-top:4px">
    <li><b class="g">QR 주문 · 결제</b>: 홀 주문 응대를 없앰</li>
    <li><b class="g">셀프 주류 냉장고</b>: 주류 서빙을 없앰(06장 셀프 주류 레퍼런스 참고)</li>
    <li><b class="g">업소용 식기세척기</b>: 철판 · 팬 설거지 시간을 줄이는 핵심 장비. 10장 주방 설비 예산에서 우선 확보(추정 300~500만 원)</li>
    <li><b class="g">상시 근로자 5명 미만 유지</b>: 근로기준법 일부 규정(연장 · 야간 가산 등) 적용이 달라 인건비 부담이 작음. 적용 범위는 노무사 확인 필요</li>
  </ul></div>'''
a,b=sec(5); r=s.index('</div><aside class="rail">',a); s=s[:r]+staff+s[r:]

# ---------- s7 두끼 비교
dk=f'''
  <h4 class="h4">가장 닮은 선례: 두끼(즉석 떡볶이 뷔페)와 비교</h4>
  <div class="msg" style="font-size:15px">‘와서 직접 요리하는 재미’는 두끼가 10년 넘게 검증했습니다.<br>씨파이브는 그 재미를 <b class="g">술자리 · 저녁 시간 · 집으로 가져가는 키트</b>로 옮깁니다.</div>
  <p>두끼는 재료와 소스를 골라 테이블에서 직접 떡볶이를 끓여 먹는 정액제 뷔페로, 2014년 시작해 국내외로 넓게 퍼진 국내 대표 셀프 조리 브랜드입니다. 손님이 고르고 · 직접 요리하는 경험은 씨파이브의 C1 · C2와 같습니다. 차이는 <b>무엇을 팔고, 언제, 누구에게 파느냐</b>에 있습니다.</p>
  <table><tr><th style="width:120px">비교</th><th>두끼</th><th>씨파이브 (C FIVE)</th></tr>
  <tr><td class="k">업태</td><td>즉석 떡볶이 무한리필 뷔페 (식사)</td><td>밀키트를 골라 직접 요리하는 <b class="g">술집</b></td></tr>
  <tr><td class="k">손님 경험</td><td>재료 · 소스 골라 테이블에서 직접 조리</td><td>같음 (C1 고르고 · C2 요리하고) + C3 찍고 · C4 마시고 · C5 가져가고</td></tr>
  <tr><td class="k">가격 구조</td><td>성인 1인 정액 약 10,900~11,900원 <span class="prs">보도</span></td><td>테이블 이용료 4,000 + 키트 1인분 8,000 + 주류 (1인 약 23,000원) <span class="tag">가정</span></td></tr>
  <tr><td class="k">핵심 고객 · 시간</td><td>10~20대, 점심 · 저녁 식사</td><td>20~30대, 저녁 ~ 심야 술자리</td></tr>
  <tr><td class="k">메뉴</td><td>떡볶이 한 가지 카테고리 + 사이드</td><td>여러 안주 키트, 시즌마다 교체</td></tr>
  <tr><td class="k">원가 관리</td><td>무한리필이라 손님이 많이 먹을수록 원가 상승</td><td>1인분 단위 키트라 원가가 고정되고 폐기만 관리</td></tr>
  <tr><td class="k">주 이익원</td><td>정액 식사 매출</td><td><b class="g">주류</b> · 이용료(원가가 낮음) · 포장 키트</td></tr>
  <tr><td class="k">매장 밖 판매</td><td>마트 · 온라인 떡볶이 밀키트 판매</td><td>매장에서 먹어 본 키트를 그 자리에서 포장 (처음부터 설계)</td></tr>
  <tr><td class="k">규모</td><td>국내 222곳 · 해외 156곳(2023.9) <span class="prs">위키</span>, 해외 점포 164곳 · 해외 매출 1,230억 원(2023) <span class="prs">보도</span></td><td>1호점 준비 단계</td></tr></table>
  <div class="box"><b>두끼에서 배울 것 · 다르게 갈 것</b><ul style="margin-top:4px">
    <li><b class="g">검증된 것:</b> 한국 소비자는 ‘직접 끓여 먹는 재미’에 돈을 냅니다. 셀프 조리 매장이 10년 넘게 수백 곳으로 유지된 것이 근거입니다.</li>
    <li><b class="g">확장성:</b> 두끼의 해외 확장은 셀프 조리 업태가 표준화하기 쉽고 해외에서도 통한다는 근거로, 13장 프랜차이즈 계획을 뒷받침합니다.</li>
    <li><b class="g">다르게 갈 것:</b> 무한리필 대신 1인분 키트(원가 안정), 식사 대신 술자리(주류 마진), 떡볶이 한 가지 대신 시즌 안주(재방문 이유), 매장 안에서 끝나지 않는 포장 판매(C5).</li>
    <li><b class="p">위험:</b> 두끼나 비슷한 셀프 조리 브랜드가 주류 · 야간 메뉴를 붙이면 가장 강한 경쟁자가 됩니다. 아래 진입장벽 보완책(키트 R&amp;D · 공급망 · 멤버십)으로 대응합니다.</li>
  </ul></div>
  <p class="note">두끼 매장 수 · 가격은 위키 · 언론 보도 · 블로그 기준이며 시점이 다릅니다. 최신 수치는 공정거래위원회 가맹사업 정보공개서로 확인이 필요합니다.</p>
'''
a,b=sec(7); r=s.index('<h4 class="h4">진입장벽이 낮다는 약점과 보완책</h4>',a); s=s[:r]+dk+s[r:]
card=f'''<div class="card"><h3>두끼 매장 규모 (2023년 9월)</h3>{hbars([('국내',222,DG),('해외',156,M)],260,W=300,lw=50,unit='곳')}<div class="src"><span class="prs">보도</span> 나무위키(2023.9) · 해외 점포 164곳 · 해외 매출 1,230억 원(2023, 네이트 뉴스) — 집계 기준 상이</div></div>'''
a,b=sec(7); r=s.index('<div class="card"><h3>왜 ‘쌓는 장벽’',a); s=s[:r]+card+s[r:]
s=s.replace('기획서 v2.4 ·','기획서 v2.5 ·')
open(dst,'w').write(s); print('ok')
