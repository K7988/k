import sys; sys.path.insert(0,'/tmp/claude-0/s/469348410141/scratchpad/nc')
src=open('/tmp/claude-0/s/469348410141/scratchpad/nc/build.py').read()
exec(src[:src.index('# ---------- 01 Overview')])
REPORT='넥케어 보고서 색 적용 가이드'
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
import base64,glob
def img(f): return 'data:image/png;base64,'+base64.b64encode(open(f).read() if False else open(f,'rb').read()).decode()
def ba(b,a,cap):
    return f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm">
<figure style="margin:0"><img src="{img(b)}" style="width:100%;border:0.6pt solid #CDD3D1"><figcaption style="font-size:7pt;color:#6A2563;font-weight:700;margin-top:1mm">BEFORE · v0.6</figcaption></figure>
<figure style="margin:0"><img src="{img(a)}" style="width:100%;border:0.6pt solid #CDD3D1"><figcaption style="font-size:7pt;color:#17704F;font-weight:700;margin-top:1mm">AFTER · v0.7</figcaption></figure></div>
<div style="font-size:6.8pt;color:#5E6866;margin-top:1.5mm">{cap}</div>'''
MT='다음 문서에 적용'
page2(1,'Diagnosis',
 '제안서는 괜찮고 적용본은 어색했던 이유는 \'색의 양\'보다<br>\'색의 자리\'였습니다. 그린이 범주 구분에 쓰이고 샌드가 세 번째 색으로<br>끼어들면서, 강조가 아닌 장식이 되어 버렸습니다.',
 '같은 페이지, 색 자리만 바꾼 비교', ba('tb-11.png','ta-11.png','09장 연동 방식 평가 — A · B · C를 그린 · 샌드 · 회색으로 칠하던 것을, 권장안 A만 그린으로 두고 B · C는 회색 농도로 구분'),
 tbl(['진단','v0.6에서 생긴 일','원인'],[
   [('그린 남용','k'),'범주 A, 동전형 점, 자석패치 원 등에 그린','기존 마젠타 자리를 그대로 치환'],
   [('샌드 침입','k'),'B안 · 밴드형 · 온열 등 세 번째 색으로 등장','기존 골드 자리를 그대로 치환'],
   [('큰 면적 채색','k'),'규제 단계 막대 4개가 각각 진한 색 덩어리','면적이 큰 도형에 진한 색'],
   [('모두 칠한 산점도','k'),'대응 상품 6개 원이 각자 색을 가짐','주인공 없이 범주별 색'],
   [('상태 표시 혼선','k'),'\'허용\'과 \'위반\' 배지가 비슷한 무게','중립 상태에도 색 배정'],
   [('색 비율','k'),('측정상 제안서와 비슷','hi'),'문제는 양이 아니라 위치']],
  '페이지별 색 면적을 측정한 결과 그린 · 회색 비율은 제안서와 비슷했습니다. 차이는 \'무엇에\' 색을 칠했는가였습니다.'),
 '해석 — 색은 치환하는 것이 아니라 다시 배정하는 것',
 ['스타일 제안서가 자연스러웠던 것은 처음부터 \'그린은 결론, 플럼은 경고, 나머지는 회색\'이라는 규칙으로 만들었기 때문이다. 반면 적용본은 기존 보고서의 색을 일대일로 바꿨다. 마젠타 자리는 모두 그린이, 골드 자리는 모두 샌드가 됐다.',
  '기존 보고서에서 마젠타는 강조와 범주 구분, 경고를 모두 맡고 있었다. 그 자리를 그대로 그린으로 바꾸자 그린이 \'결론\'이 아니라 \'아무거나\'를 뜻하게 됐다. 독자는 녹색을 봐도 어디가 핵심인지 알 수 없었다.',
  '면적도 문제였다. 규제 단계 도표처럼 큰 막대를 진한 녹색 · 샌드 · 회색으로 채우자 페이지 위쪽이 무거워졌다. 제안서의 도형은 작고 옅었다. 같은 색이라도 면적이 크면 전혀 다른 인상이 된다.',
  '그래서 v0.7은 색을 바꾸지 않고 자리를 다시 정했다. 차트마다 그린은 넥케어나 권장안 하나, 플럼은 경고 하나만 남기고 나머지를 모두 회색 농도로 돌렸다. 샌드는 보고서에서 뺐다.'],
 ['원인: 색 치환 (마젠타 → 그린)','그린이 범주 · 강조 · 장식을 모두 맡음','큰 도형에 진한 색 = 무거움','해법: 자리 재배정 + 샌드 제거'],
 MT,
 ['색을 바꿀 때는 기존 색을 치환하지 말고, 요소마다 \'결론인가 · 경고인가 · 비교인가\'를 먼저 정한 뒤 색을 다시 배정한다.',
  '넥케어 사업계획서와 자석 건강용품 보고서도 같은 순서로 작업한다.'])

def budget():
    rows=[('메시지 옆 세로선','그린',1,'s'),('차트 핵심 1개 (넥케어 · 권장안)','그린',1,'g'),('큰 숫자 · 첫 글자 · 결론 띠 제목','그린',3,'g'),('경고 막대 · 위반 배지','플럼',1,'p'),
          ('표 안 강조 문구 (.hi)','플럼',2,'p'),('비교 대상 · 기준선','회색 2단',0,'n'),('범주 구분 (A · B · C 등)','회색 농도',0,'n')]
    W,H=520,262; b=''
    b+=t(330,12,'페이지당 최대',9,'#5E6866','middle',700)
    for i,(a,c,n,st) in enumerate(rows):
        y=20+i*33; col={'g':'#17704F','s':'#17704F','p':'#6A2563','n':'#7F8A88'}[st]
        b+=f'<rect x="0" y="{y}" width="520" height="29" fill="{"#F6F7F7" if i%2==0 else "#fff"}"/>'
        b+=t(8,y+18,a,10,'#1B2A2F','start',600,'font-family="Noto Sans KR"')
        if n:
            for k in range(n): b+=f'<rect x="{300+k*22}" y="{y+8}" width="16" height="13" fill="{col}"/>'
        else: b+=t(300,y+18,'제한 없음',9,'#5E6866')
        b+=t(512,y+18,c,10,col,'end',700)
    b+=t(0,256,'한 페이지의 그린 요소는 4~5개, 플럼은 3개 이내. 넘치면 회색으로 돌린다.',8.3,'#5E6866')
    return svg(W,H,b)
page2(2,'Placement Rules',
 '적용 규칙은 \'페이지당 예산\'으로 정합니다. 그린은 결론을 가리키는<br>4~5곳, 플럼은 경고 3곳 이내, 나머지는 모두 회색 농도로 구분합니다.<br>큰 면적에는 진한 색을 쓰지 않습니다.',
 '페이지당 색 예산', budget(),
 tbl(['요소','색 자리','금지'],[
   [('막대 · 선 차트','k'),'핵심 1개만 그린, 경고는 플럼, 나머지 회색','범주마다 다른 색'],
   [('산점도 · 포지셔닝','k'),'넥케어 1개만 그린, 비교 대상 1개 진회색','모든 점 채색'],
   [('큰 도형 (단계 · 면적)','k'),'옅은 회색 바탕 + 선, 해당 단계만 진하게','진한 색 면 채우기'],
   [('상태 배지','k'),'위반만 플럼 채움, 나머지 흰색 · 회색 테두리','허용에도 색'],
   [('표','k'),'강조 문구 플럼 2개 이내','칸 채색 · 머리행 채색'],
   [('결론 띠 · 해석 박스','k'),('포그 · 라이트 그레이 + 그린 윗선','hi'),'박스마다 다른 바탕']],
  '이 규칙으로 자석패치 보고서 v0.7을 다시 만들었습니다. 오른쪽 아래 비교는 06장(대응 상품 포지셔닝)입니다.'),
 '해석 — 자리를 정하면 색은 적어도 된다',
 ['규칙의 핵심은 색마다 자리를 정해 두는 것이다. 그린은 페이지의 시작(메시지 선)과 끝(결론 띠), 그리고 그 사이의 핵심 데이터 하나를 잇는다. 독자는 녹색만 따라가도 페이지의 주장을 읽을 수 있다.',
  '플럼은 경고 전용이다. 차트에서는 \'효과 없음\' 같은 반증 데이터 하나, 표에서는 \'위반\' \'미확인\' 같은 문구 두 개 이내만 칠한다. 경고가 많아지면 경고가 아니게 된다.',
  '나머지는 모두 회색이 맡는다. 범주를 나눠야 할 때는 색을 늘리지 않고 회색의 농도(진회색 · 연회색)로 나눈다. 이번에 샌드를 뺀 것도 같은 이유다. 세 번째 색은 대부분 장식이 된다.',
  '면적이 큰 도형은 색이 아니라 선과 옅은 바탕으로 그린다. 규제 단계 도표는 모든 단계를 연회색으로 두고, 자석패치가 속한 2등급만 진하게, 넥케어 시작 위치만 그린 선으로 표시했다.'],
 ['그린: 메시지 선 → 핵심 1개 → 결론 띠','플럼: 경고 3개 이내','범주는 회색 농도로','큰 도형은 선 + 옅은 바탕'],
 MT,
 ['v0.7에서 이 규칙을 지켰는지 페이지마다 그린 · 플럼 개수를 세어 점검했다. 다음 문서도 같은 체크로 마무리한다.',
  '규칙이 정해지면 바탕색(그레이 · 그레이지 · 아이보리)은 문서 성격에 따라 바꿔도 인상이 무너지지 않는다.'],
 mini=('06장 비교', f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:2mm"><img src="{img("tb-08.png")}" style="width:100%;border:0.5pt solid #CDD3D1"><img src="{img("ta-08.png")}" style="width:100%;border:0.5pt solid #CDD3D1"></div><div style="font-size:6.5pt;color:#5E6866;margin-top:1mm">왼쪽 v0.6 · 오른쪽 v0.7</div>'))
cover=f'''<section class="page cv"><div class="cvr" style="top:58mm"><div class="kick">COLOR PLACEMENT GUIDE</div>
<div class="ttl">색의 비율과<br>자리 다시 정하기</div><div class="sub">포레스트 에디토리얼 · 그레이 적용 가이드와 자석패치 보고서 v0.7</div><div class="bar"></div>
<div class="sub" style="font-size:7.6pt;color:#8a93a3">2026. 12. · 적용 가이드 v0.1</div></div></section>'''
import re as _re
pages=[_re.sub(r'(· )(\d+)(</div></section>)',lambda m:m.group(1)+str(int(m.group(2))-1)+m.group(3),p) for p in pages]
html=f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{REPORT}</title><style>{CSS}</style></head><body>{cover}{"".join(pages)}</body></html>'
open('/tmp/claude-0/s/469348410141/scratchpad/nc/guide.html','w').write(html); print('ok')
