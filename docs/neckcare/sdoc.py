import sys; sys.path.insert(0,'/tmp/claude-0/s/469348410141/scratchpad/nc')
src=open('/tmp/claude-0/s/469348410141/scratchpad/nc/build.py').read()
exec(src[:src.index('# ---------- 01 Overview')])
REPORT='넥케어 보고서 스타일 제안'
MINI={}
pages=[]
def page2(n,label,msg,chart_title,left,right,it,paras,info,mean_title,mean,legend_html='',mini=None):
    p1=paras[0]
    ps=f'<p><span class="dc">{p1[0]}</span>{p1[1:]}</p>'+''.join(f'<p>{x}</p>' for x in paras[1:2])
    ps2=''.join(f'<p>{x}</p>' for x in paras[2:])
    mh=f'<figure><figcaption>{mini[0]}</figcaption>{mini[1]}</figure>' if mini else ''
    its=info[:2] if mini else info
    pages.append(f'''<section class="page">
<div class="hd"><div><div class="num">{n:02d}</div><div class="lab">{label}</div></div><div class="msg">{msg}</div></div>
<div class="top"><div><div class="ct">{chart_title}</div>{left}{legend_html}</div><div>{right}</div></div>
<div class="rule"></div><div class="it">{it}</div>
<div class="int"><div>{ps}</div><div>{ps2}</div><div class="box">{mh}{''.join(f'<div class="it2">{i}</div>' for i in its)}</div></div>
<div class="mean"><h4>{mean_title}</h4><div class="c2"><p>{mean[0]}</p><p>{mean[1]}</p></div></div>
<div class="ft">{REPORT} · {n+2}</div></section>''')
MT='사업 검토에 주는 의미'
def pill(x,y,txt,st):
    col={'no':('#fbe9f1',MAG),'mix':('#f1e7cc',GOLD),'na':('#eef1f6',NAVY)}[st]
    return f'<rect x="{x}" y="{y-13}" width="118" height="19" rx="9.5" fill="{col[0]}" stroke="{col[1]}"/>'+t(x+59,y+1,txt,10,col[1],'middle',700)
MT='넥케어 보고서에 적용'
def bench():
    refs=[('McKinsey','딥 블루 + 뉴트럴',[3,1,1,3]),('The Economist','레드 태그 + 블루 그레이',[3,3,1,2]),('Financial Times','샐먼 종이 + 클라렛 · 옥스퍼드',[2,2,3,2]),
          ('Deloitte Insights','블랙 + 그린 점 강조',[3,1,1,3]),('Datawrapper · Urban','그레이 기본 + 강조 1색',[3,1,1,3]),('지금까지 v0.1~0.4','다색 · 빗금 · 채운 표머리',[1,1,1,1])]
    heads=['강조색 절제','시그널 장치','종이 배경','회색 기본']
    W,H=520,262; x0=250; cw=(520-x0)/4; b=''
    for j,hh in enumerate(heads): b+=t(x0+cw*j+cw/2,14,hh,9.5,'#1B2A2F','middle',700)
    for i,(a,d,v) in enumerate(refs):
        y=24+i*38; last=i==5
        b+=f'<rect x="0" y="{y}" width="520" height="34" fill="{"#F8F7F3" if i%2==0 else "#fff"}"/>'
        b+=t(6,y+15,a,10.5,'#6A2563' if last else '#1B2A2F','start',700,'font-family="Noto Sans KR"')+t(6,y+28,d,8.6,'#8A9391')
        for j,val in enumerate(v):
            cx=x0+cw*j+cw/2-14
            for k in range(3): b+=f'<circle cx="{cx+k*14}" cy="{y+17}" r="5" fill="{("#6A2563" if last else "#17704F") if k<val else "#fff"}" stroke="{("#6A2563" if last else "#17704F") if k<val else "#CDD3D1"}"/>'
    b+=t(0,258,'●●● = 해당 특징이 뚜렷함. 공개 브랜드 자료 · 스타일 가이드 · 제3자 분석을 바탕으로 한 정성 비교.',8.3,'#8A9391')
    return svg(W,H,b)
page2(1,'Benchmark',
 '잘 읽히는 공개 보고서들은 공통적으로 색을 \'적게\' 씁니다.<br>회색과 잉크색이 바탕을 맡고, 강조색 하나가 핵심만 짚습니다.<br>지금까지 우리 보고서는 색이 너무 많아 강조가 서로 부딪혔습니다.',
 '공개 보고서 디자인 특징 비교', bench(),
 tbl(['참고 보고서','관찰한 특징','가져올 점'],[
   [('McKinsey','k'),'블루 중심, 차트 색은 기능적으로 사용','차트마다 핵심 1개만 강조색'],
   [('The Economist','k'),'레드 상단선 · 태그, 그레이 격자','페이지 머리에 강조색 \'표식\' 하나'],
   [('Financial Times','k'),'샐먼 종이색 배경, 클라렛 · 옥스퍼드','순백 대신 따뜻한 종이색 박스'],
   [('Deloitte Insights','k'),'블랙 + 그린, 그린은 아껴서 강조','브랜드 그린은 숫자 · 선에만'],
   [('Datawrapper · Urban','k'),'회색을 기본으로, 강조색은 핵심만','비교 대상은 회색, 주인공만 색'],
   [('공통','k hi'),'표는 채우지 않고 가는 선으로 구분',('표 머리 채색 제거','hi')]],
  '출처: McKinsey 아이덴티티 소개 · Umbrex 차트 가이드 · Economist 스타일 분석(TDS) · FT Origami o-colors · Pentagram Deloitte Insights · Datawrapper 색 가이드 · Urban Institute 스타일 가이드.'),
 '해석 — 색은 장식이 아니라 신호다',
 ['참고한 보고서들은 업종도 나라도 다르지만 색을 쓰는 원칙이 놀랍도록 같다. 화면의 대부분은 잉크색 글자와 흰 종이, 회색 차트가 차지하고, 브랜드 색은 전체의 10% 안팎에서 \'여기를 보라\'는 신호로만 쓰인다.',
  '이코노미스트는 빨간 상단선과 작은 태그로 페이지를 표시하고, FT는 샐먼색 종이로 신문 전체의 인상을 만든다. 딜로이트는 초록을 로고의 점과 핵심 수치에만 아낀다. 차트 가이드들도 비교 대상은 회색으로 두고 주인공만 색을 주라고 권한다.',
  '지금까지 우리 보고서는 반대였다. 빗금 패턴, 채운 표 머리, 마젠타 · 연두 · 보라 · 갈색이 한 페이지에 함께 나오면서 무엇이 중요한지 색이 말해 주지 못했다. 색을 바꿀 때마다 \'영 아니다\'라는 느낌이 든 이유도 여기에 있다.',
  '그래서 이번 제안은 색을 고르는 일보다 색의 역할을 정하는 일에서 시작했다. 바탕 · 구조 · 강조 · 경고에 각각 한 색씩만 배정하고, 나머지는 모두 회색 계열로 물러나게 했다.'],
 ['원칙 1: 회색이 기본, 강조는 1색','원칙 2: 표는 채우지 말고 선으로','원칙 3: 따뜻한 종이색 박스','원칙 4: 경고색은 별도로 1색'],
 MT,
 ['차트에서 넥케어 · 권장안 · 핵심 수치만 포레스트 그린으로 칠하고, 비교 대상은 회색으로 둔다. 독자는 색만 보고도 결론을 찾을 수 있다.',
  '\'위반\' \'효과 없음\' 같은 경고는 딥 플럼으로 분리한다. 초록(좋음 · 브랜드)과 플럼(주의)이 겹치지 않아 의미가 섞이지 않는다.'])

def swatch():
    P=[('잉크','#1B2A2F','글자 · 구조선 · 표 머리선',60),('종이','#F4F2EC','해석 박스 · 하단 바탕',20),('회색','#9AA6A4','비교 대상 차트',10),
       ('포레스트 그린','#17704F','브랜드 강조 · 핵심 수치',7),('딥 플럼','#6A2563','경고 · 꼭 볼 문장',2),('샌드','#CBB089','보조 범주 (드물게)',1)]
    W,H=520,262; b=''
    for i,(nm,hx,role,pct) in enumerate(P):
        x=4+(i%3)*172; y=4+(i//3)*96
        b+=f'<rect x="{x}" y="{y}" width="160" height="50" fill="{hx}" stroke="#CDD3D1"/>'
        b+=t(x,y+66,nm,11,'#1B2A2F','start',700,'font-family="Noto Sans KR"')+t(x+160,y+66,hx.upper(),9,'#8A9391','end')+t(x,y+80,role,8.8,'#3A4648')
    b+=t(0,214,'면적 비율 (권장)',9.5,'#1B2A2F','start',700)
    x=0
    for nm,hx,role,pct in P:
        w=516*pct/100; b+=f'<rect x="{x}" y="222" width="{w}" height="16" fill="{hx}" stroke="#fff" stroke-width="0.6"/>'
        if pct>=7: b+=t(x+4,234,f'{pct}%',8.5,'#fff' if hx in('#1B2A2F','#17704F','#9AA6A4') else '#1B2A2F','start',700)
        x+=w
    b+=t(0,256,'잉크와 종이가 80%, 강조 두 색을 합쳐도 10% 미만이 되도록 운용합니다.',8.3,'#8A9391')
    return svg(W,H,b)
page2(2,'Proposed Style',
 '제안 스타일은 \'포레스트 에디토리얼\'입니다. 잉크 · 종이 · 회색이<br>바탕을 만들고, 포레스트 그린이 넥케어와 핵심을, 딥 플럼이 경고를<br>맡습니다. 건강 · 신뢰의 녹색과 강한 보라를 역할로 나눴습니다.',
 '포레스트 에디토리얼 팔레트', swatch(),
 tbl(['요소','이전 (v0.1~0.4)','제안'],[
   [('표','k'),'머리행 채색 · 행 번갈아 채색','잉크 굵은 선 + 가는 회색 선, 바탕 흰색'],
   [('차트','k'),'빗금 패턴 · 4색 이상 혼용','평면 채색 · 회색 기본 + 그린 1색 강조'],
   [('강조 문구','k'),'마젠타 · 보라 · 형광 밑줄',('딥 플럼 굵은 글씨','hi')],
   [('큰 숫자 · 첫 글자','k'),'강조색과 동일','포레스트 그린'],
   [('선 · 구분','k'),'색마다 다른 선','잉크 단일 (메시지 옆 선만 그린)'],
   [('박스','k'),'회색 · 연두 · 크림 등 혼용','종이색 #F4F2EC 하나로 통일']],
  '본문 글꼴은 그대로 Noto Sans KR + IBM Plex Sans KR. 색 대비는 흰 바탕 기준 잉크 · 그린 · 플럼 모두 본문 글자로 읽기 충분한 수준으로 골랐습니다.'),
 '해석 — 왜 그린과 플럼인가',
 ['포레스트 그린은 건강 · 자연 · 신뢰를 함께 떠올리게 하면서도 형광 연두처럼 가볍지 않다. 중장년 고객을 위한 건강 의류 브랜드와 어울리고, 흰 종이 위에서 글자색으로 써도 충분히 진하다.',
  '딥 플럼은 앞서 요청하신 \'강력한 보라\'를 경고와 핵심 문장 전용으로 옮긴 것이다. 초록과 보라는 색약이 있는 독자에게도 쉽게 구별되는 조합이라, 빨강-초록 조합보다 안전하다.',
  '갈색 계열은 선 대신 종이색 박스로 흡수했다. 따뜻한 베이지 종이(#F4F2EC)가 FT의 샐먼처럼 보고서 전체에 온기를 주면서, 선은 잉크 한 색으로 정리해 지저분함을 없앴다.',
  '가장 큰 변화는 표와 차트다. 채운 표 머리와 빗금을 걷어내자 같은 내용이 훨씬 가볍게 읽힌다. 차트는 회색이 비교를 맡고 그린이 결론을 가리킨다.'],
 ['그린: 건강 · 신뢰 · 넥케어 브랜드','플럼: 경고 · 꼭 볼 문장','종이색 박스로 따뜻함','표 · 차트에서 채색 걷어내기'],
 MT,
 ['넥케어 사업계획서와 자석 건강용품 보고서도 같은 규칙으로 바꾸면 세 문서가 하나의 시리즈처럼 보인다.',
  '향후 브랜드 로고 · 상세페이지를 만들 때도 포레스트 그린을 대표색으로 두면 보고서와 제품의 인상이 이어진다.'])
cover=f'''<section class="page cv"><div class="cvr" style="top:58mm"><div class="kick">REPORT STYLE PROPOSAL</div>
<div class="ttl">포레스트<br>에디토리얼</div><div class="sub">공개 보고서 벤치마크와 넥케어 보고서 스타일 제안</div><div class="bar"></div>
<div class="sub" style="font-size:7.6pt;color:#8a93a3">2026. 12. · 제안 v0.1</div></div></section>'''
pages=[p.replace(f'{REPORT} · 3',f'{REPORT} · 2').replace(f'{REPORT} · 4',f'{REPORT} · 3') for p in pages]
html=f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{REPORT}</title><style>{CSS}</style></head><body>{cover}{"".join(pages)}</body></html>'
open('/tmp/claude-0/s/469348410141/scratchpad/nc/sdoc.html','w').write(html); print('ok')
