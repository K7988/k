import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
M='#D6246E'; G='#7F8A88'; DG='#5E6866'; LG='#CDD3D2'; INK='#1B2A2F'
F='font-family="IBM Plex Sans KR, sans-serif"'
def hbars(rows,mx,unit='',w=620,lw=170,hl=()):
    o=f'<svg viewBox="0 0 {w} {len(rows)*26+6}" width="100%" {F}>'
    for i,(lab,v) in enumerate(rows):
        y=i*26; bw=v/mx*(w-lw-90); c=M if i in hl else G
        o+=f'<text x="{lw-8}" y="{y+16}" font-size="11.5" text-anchor="end" fill="{INK}">{lab}</text><rect x="{lw}" y="{y+4}" width="{bw:.1f}" height="16" fill="{c}"/><text x="{lw+bw+6:.1f}" y="{y+16}" font-size="11.5" font-weight="700" fill="{M if i in hl else INK}">{v:,}{unit}</text>'
    return o+'</svg>'
def sec(n,title,en,msg,body):
    return f'''
<!-- {n:02d} -->
<section id="s{n}">
  <div class="sh"><span class="no">{n:02d}</span><h2>{title}</h2><span class="en">{en}</span></div>
  <div class="msg">{msg}</div>
{body}
</section>
'''
def tbl(head,rows,widths=None):
    h=''.join(f'<th{(" style=%swidth:%s%s" % (chr(34),widths[i],chr(34))) if widths and widths[i] else ""}>{x}</th>' for i,x in enumerate(head))
    return '<table><tr>'+h+'</tr>'+''.join('<tr>'+''.join(f'<td{" class=k" if j==0 else ""}>{c}</td>' for j,c in enumerate(r))+'</tr>' for r in rows)+'</table>'

# ---------- 09 초기 사업비
cap=[('인테리어 (30평 × 평당 170만)',5100),('테이블 조리 · 배기 · 소방',1800),('키트 준비 주방 · 냉장 쇼케이스',1200),('셀프 주류 냉장고 · 탭',400),('포토 조명 · 간판 · 사인',500),('키트 개발 · 브랜드 디자인 · 인허가',400),('POS · 테이블오더 · 집기 · 그릇',600),('초기 재고 · 오픈 마케팅 · 교육',500)]
capsum=sum(v for _,v in cap)
tot=[('시설 · 개업비 (감가 · 소진)',capsum),('임차 보증금 (회수 가능)',5000),('운영 예비비 (초기 3~6개월)',3000)]
T=sum(v for _,v in tot)
stk=f'<svg viewBox="0 0 620 70" width="100%" {F}>'; x=0
for (lab,v),c,tc in zip(tot,[INK,G,LG],['#fff','#fff',INK]):
    w=v/T*620; stk+=f'<rect x="{x:.1f}" y="6" width="{w:.1f}" height="30" fill="{c}"/><text x="{x+6:.1f}" y="26" font-size="11.5" font-weight="700" fill="{tc}">{v:,}</text><text x="{x+2:.1f}" y="56" font-size="10.5" fill="{DG}">{lab.split(" (")[0]}</text>'; x+=w
stk+='</svg>'
b09=f'''  <p>1호점(약 30평 · 40석, 생활권 상권 1층)을 기준으로 초기 사업비를 산출했습니다. 08장 수익성 추정에 쓴 초기 투자 1억 500만 원(보증금 제외)을 항목별로 나누고, 보증금과 운영 예비비를 더해 <b class="g">총 소요 자금 1억 8,500만 원</b>으로 잡았습니다.</p>
  <h4 class="h4">총 소요 자금 구성 (만 원)</h4>{stk}
  <h4 class="h4">시설 · 개업비 세부 (만 원, 합계 {capsum:,})</h4>{hbars(cap,5100,'',lw=230,hl=(1,))}
  <p class="note">마젠타 항목(테이블 조리 · 배기 · 소방)은 일반 주점에 없는 이 업태 고유 비용입니다. 단가는 모두 기획 단계 가정이며, 시공 · 설비 업체 견적으로 다시 정해야 합니다. 권리금은 0원(공실 · 신축 상가)으로 가정했으며, 권리금이 붙으면 그만큼 출자가 늘어납니다.</p>
{tbl(['구분','금액','성격','비고'],[
 ['시설 · 개업비','10,500만 원','감가상각 · 소진','60개월 감가 (월 150만 원, 08장 반영)'],
 ['임차 보증금','5,000만 원','<b class="g">회수 가능 자산</b>','계약 종료 시 반환 (임대료 체납 · 원상복구비 차감)'],
 ['운영 예비비','3,000만 원','완충 자금','오픈 초기 적자 · 계절 비수기 대비'],
 ['<b>합계</b>','<b>18,500만 원</b>','',''] ],['120px','110px','120px',None])}
  <div class="box"><b>절감 여지</b><ul style="margin-top:4px"><li>철거 비용이 적고 배기 설비가 남아 있는 <b class="g">고깃집 · 주점 폐점 매장</b>을 인수하면 조리 · 배기 비용(1,800만 원)의 상당 부분을 줄일 수 있습니다.</li><li>인테리어는 ‘사진에 찍히는 곳’(테이블 · 조명 · 포토 스팟)에 집중하고, 나머지는 최소화합니다.</li></ul></div>'''

# ---------- 10 투자 구조
cash={'보수':4.3,'기본':585.7,'낙관':1330.1}; ramp=[-300,-150,0]; P=15000
ser={}; rec={}
for k,c in cash.items():
    cum=0; out=[]; r=None
    for t in range(1,61):
        cf=ramp[t-1] if t<=3 else c
        sh=0.8 if cum<P else 0.5
        cum+=max(cf,0)*sh; out.append(cum)
        if r is None and cum>=P: r=t
    ser[k]=out; rec[k]=r
W,H,L,Tp=620,250,50,16; pw,ph=W-L-20,H-Tp-40; ymax=50000
X=lambda m:L+m/60*pw; Y=lambda v:Tp+ph-min(v,ymax)/ymax*ph
lc=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}>'
for v in (0,10000,20000,30000,40000,50000):
    lc+=f'<line x1="{L}" y1="{Y(v):.1f}" x2="{L+pw}" y2="{Y(v):.1f}" stroke="{"#1B2A2F" if v==0 else "#DAD9D2"}"/><text x="{L-6}" y="{Y(v)+4:.1f}" font-size="10" text-anchor="end" fill="{DG}">{v//10000 if v else 0}{"억" if v else ""}</text>'
for m in (12,24,36,48,60):
    lc+=f'<text x="{X(m):.1f}" y="{Tp+ph+16}" font-size="10" text-anchor="middle" fill="{DG}">{m}개월</text>'
lc+=f'<line x1="{L}" y1="{Y(P):.1f}" x2="{L+pw}" y2="{Y(P):.1f}" stroke="{INK}" stroke-dasharray="5 4"/><text x="{L+4}" y="{Y(P)-5:.1f}" font-size="10.5" fill="{INK}" font-weight="700">투자 원금 1억 5,000만 원</text>'
for k,c,wd in [('보수',LG,2),('낙관',G,2),('기본',M,3)]:
    pts=' '.join(f'{X(i+1):.1f},{Y(v):.1f}' for i,v in enumerate(ser[k]))
    lc+=f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{wd}"/>'
    lx=X(60); ly=Y(ser[k][-1])
    lc+=f'<text x="{lx-4:.1f}" y="{ly-6:.1f}" font-size="11" text-anchor="end" font-weight="700" fill="{c if k!="보수" else DG}">{k} {ser[k][-1]/10000:.1f}억</text>'
    if rec[k]: lc+=f'<circle cx="{X(rec[k]):.1f}" cy="{Y(P):.1f}" r="5" fill="{c}"/><text x="{X(rec[k]):.1f}" y="{Y(P)+16:.1f}" font-size="10" text-anchor="middle" fill="{c}" font-weight="700">{rec[k]}개월</text>'
lc+='</svg>'
b10=f'''  <p>투자자는 <b>자금만 출자</b>하고 운영은 운영자(대표)가 맡습니다. 투자자가 먼저 원금을 돌려받도록 이익을 <b class="g">‘원금 회수 전 80% → 회수 후 50%’</b>로 나누는 우선 회수형 구조를 제안합니다. 원금이나 수익을 약속하는 구조가 아니라, 실제로 난 이익을 먼저 많이 나누는 구조입니다.</p>
{tbl(['구분','운영자(대표)','출자 투자자'],[
 ['출자금','3,500만 원 + 운영 노무','1억 5,000만 원 (예: 3명 × 5,000만 원)'],
 ['역할','매장 운영 · 인력 · 메뉴 · 마케팅 총괄, 월 보고','출자만 (경영 참여 없음), 분기 회계 열람권'],
 ['지분 (법인 설립 시)','50%','50% (출자 비율로 배분)'],
 ['급여','매니저 급여(월 인건비에 포함)','없음'],
 ['이익 배분 — 원금 회수 전','20%','<b class="g">80%</b> (원금 1억 5,000만 원이 다 돌아올 때까지)'],
 ['이익 배분 — 원금 회수 후','50%','50% (지분 비율)'],
 ['배분 재원 · 주기','분기마다 영업현금흐름(영업이익 + 감가상각) 중 운영 예비비 2,000만 원 유지분을 뺀 금액','동일'],
 ['청산 · 매각 시','잔여 재산을 지분 비율로','보증금 5,000만 원 반환분 포함'] ],['150px',None,None])}
  <h4 class="h4">투자자 누적 배분 추정 (B 이용료 모델 기준)</h4>{lc}
  <p class="note">오픈 1~3개월은 손실(예비비로 충당)로 가정. 기본 시나리오는 약 {rec["기본"]}개월, 낙관은 약 {rec["낙관"]}개월에 원금 회수, 보수(하루 45명)는 5년 안에 회수하지 못합니다. 세금 · 법인 비용 · 예비비 유지분은 제외한 단순 추정이며, 보증금 반환(최대 5,000만 원, 투자자 몫은 지분 비율)은 포함하지 않았습니다.</p>
{tbl(['시나리오','원금 회수 시점','5년 누적 배분','5년 배수'],[[k,(f'약 {rec[k]}개월' if rec[k] else '<b>회수 불가</b>'),f'{ser[k][-1]:,.0f}만 원',f'{ser[k][-1]/P:.2f}배'] for k in ('보수','기본','낙관')],['110px',None,None,None])}
  <div class="box"><b>꼭 지켜야 할 것 — 법적 주의</b><ul style="margin-top:4px">
    <li><b class="g">원금 보장 · 확정 수익(월 ○% 지급 등)을 약속하면 안 됩니다.</b> 인가 없이 원금이나 확정 수익을 약속하고 자금을 모으면 유사수신행위가 될 수 있고, 계약 이름이 ‘동업’이어도 실질로 판단됩니다.</li>
    <li>출자자는 <b>소수의 아는 사람</b>으로 한정하고, 공개 모집 · 광고 · 소개 수당을 두지 않습니다. 더 넓게 모으려면 증권형 크라우드펀딩 등 제도권 방식을 씁니다.</li>
    <li>주식회사 설립 후 지분 출자(+ 주주 간 계약으로 배분 순서 약정)를 기본으로 하고, 계약서는 변호사 · 세무사 검토를 받습니다. 보수 시나리오처럼 원금을 잃을 수 있다는 점을 계약서에 명시합니다.</li>
  </ul></div>'''

# ---------- 11 론칭
tasks=[('법인 설립 · 출자 계약',0,1,0),('상권 조사 · 점포 계약',0,2,0),('키트 R&D · 원가 확정',0,3,0),('팝업 테스트 (2~4주)',2,3,1),('인테리어 · 설비 · 인허가',2,4,0),('소프트 오픈 (지인 · 체험단)',4,4.5,1),('정식 오픈 · SNS 캠페인',4.5,7,1),('A/B 가격 테스트 (이용료)',7,9,0),('12개월 손익 점검 → 확장 결정',15,16,1)]
W=620; L=200; pw=W-L-10; mx=16
X=lambda m:L+m/mx*pw
gc=f'<svg viewBox="0 0 {W} {len(tasks)*24+30}" width="100%" {F}>'
for m in range(0,17,2):
    gc+=f'<line x1="{X(m):.1f}" y1="0" x2="{X(m):.1f}" y2="{len(tasks)*24+4}" stroke="#EEE"/><text x="{X(m):.1f}" y="{len(tasks)*24+20}" font-size="10" text-anchor="middle" fill="{DG}">{"M"+str(m-4) if m!=4 else "오픈"}</text>'
for i,(n,a,b,h) in enumerate(tasks):
    y=i*24+4
    gc+=f'<text x="{L-8}" y="{y+13}" font-size="11" text-anchor="end" fill="{INK}" font-weight="{700 if h else 400}">{n}</text><rect x="{X(a):.1f}" y="{y+2}" width="{X(b)-X(a):.1f}" height="14" fill="{M if h else G}"/>'
gc+='</svg>'
b11=f'''  <p>바로 매장을 열지 않고, <b class="g">팝업으로 먼저 검증한 뒤</b> 1호점을 엽니다. 핵심 질문은 세 가지입니다. ① 손님이 10분 조리를 즐기는가, ② 사진이 실제로 올라오는가, ③ 먹어 본 키트를 사 가는가.</p>
  <h4 class="h4">론칭 일정 (오픈 4개월 전 ~ 오픈 후 12개월)</h4>{gc}
{tbl(['단계','시기','할 일','통과 기준 (가정)'],[
 ['0. 준비','M−4 ~ M−2','법인 · 출자 계약, 상권 조사, 시그니처 6종 키트 개발 · 원가 확정','키트 원가율 38% 이하, 조리 10분 이내'],
 ['1. 팝업 테스트','M−2 (2~4주)','공유주방 · 팝업 공간에서 키트 + 주류 테스트, SNS 체험단 30팀','재방문 의향 60%↑, 포장 구매 20%↑, 게시물 100건↑'],
 ['2. 소프트 오픈','오픈 첫 2주','지인 · 체험단 · 동네 주민 초대, 조리 동선 · 순서 카드 보완','조리 실패 문의 5% 미만'],
 ['3. 정식 오픈','M0 ~ M3','인스타그램 · 지도 앱 리뷰 이벤트, ‘내가 만든 안주’ 사진 공모','하루 손님 45명 → 60명'],
 ['4. 안정화','M3 ~ M12','이용료 모델 A/B 테스트, 시즌 키트, 포장 · 온라인 판매 시작','12개월 차 손익분기(하루 49~52명) 도달'] ],['100px','100px',None,'170px'])}
  <p class="note">팝업 단계에서 통과 기준에 못 미치면 1호점 계약 전 컨셉 · 메뉴를 고칩니다. 팝업 비용(약 500만 원)은 초기 재고 · 오픈 마케팅 예산에서 씁니다.</p>'''

# ---------- 12 출점 위치
crit=['2030 유동','1인 가구','임대료 부담↓','SNS 노출','경쟁 주점 적음']
areas=[('대학가 생활권 (예: 관악 샤로수길)',[5,5,4,3,3]),('직장 · 주거 혼합 (예: 마포 망원 · 합정)',[4,4,3,5,3]),('신흥 상권 (예: 성동 성수 · 영등포 문래)',[4,3,2,5,4]),('대형 번화가 (예: 강남역 · 홍대 메인)',[5,3,1,4,1]),('신도시 · 역세권 (예: 경기 신도시)',[3,2,4,2,4])]
cw=70; L=270; hm=f'<svg viewBox="0 0 {L+cw*5+60} {len(areas)*30+40}" width="100%" {F}>'
for j,c in enumerate(crit): hm+=f'<text x="{L+j*cw+cw/2}" y="14" font-size="10.5" text-anchor="middle" fill="{INK}">{c}</text>'
hm+=f'<text x="{L+5*cw+30}" y="14" font-size="10.5" text-anchor="middle" font-weight="700">합계</text>'
for i,(n,v) in enumerate(areas):
    y=24+i*30; t=sum(v)
    hm+=f'<text x="{L-8}" y="{y+18}" font-size="11" text-anchor="end" font-weight="{700 if i<2 else 400}" fill="{INK}">{n}</text>'
    for j,x in enumerate(v):
        col=['#F1F2F2','#E3E6E6','#CDD3D2','#9AA6A4','#5E6866'][x-1]
        hm+=f'<rect x="{L+j*cw+2}" y="{y}" width="{cw-4}" height="26" fill="{col}"/><text x="{L+j*cw+cw/2}" y="{y+17}" font-size="11" text-anchor="middle" fill="{"#fff" if x>=4 else INK}">{x}</text>'
    hm+=f'<text x="{L+5*cw+30}" y="{y+18}" font-size="12.5" text-anchor="middle" font-weight="700" fill="{M if t>=20 else INK}">{t}</text>'
hm+='</svg>'
b12=f'''  <p>1호점은 핵심 번화가가 아니라 <b class="g">2030 · 1인 가구가 많은 생활권 상권</b>에 엽니다. 08장 민감도에서 임차료 +50%만으로 이익의 70%가 사라지므로, 임대료를 낮추는 것이 가장 확실한 방어입니다. 서울은 1인 가구 비율이 40.5%(2025)로 전국에서 가장 높습니다.</p>
  <h4 class="h4">상권 유형별 적합도 (1~5점, 정성 평가)</h4>{hm}
  <p class="note">점수는 공개 자료 기반 정성 평가이며 지역명은 유형 예시입니다. 실제 후보지는 소상공인 상권정보시스템 · 한국부동산원 임대동향 · 지자체 생활인구 데이터로 확인해야 합니다.</p>
{tbl(['점포 조건','기준','이유'],[
 ['층 · 노출','1층 (또는 1층 쇼케이스 + 2층 매장)','입구 키트 쇼케이스가 지나가는 사람에게 보여야 포장 판매가 일어남'],
 ['면적','25~35평, 테이블 10~12개','조리 테이블 40석 + 쇼케이스 + 포토 스팟'],
 ['설비','기존 배기 덕트 · 충분한 전기 용량','테이블 인덕션 20대 전력 · 배기 비용 절감'],
 ['권리금','0원 ~ 최소','초기 출자 부담과 회수 기간을 바로 늘림'],
 ['주변','편의점 · 대형 주점 바로 옆은 피함, 대학 · 오피스텔 · 원룸 밀집','가격 경쟁 회피, 1~2인 손님 · 포장 수요'] ],['100px','230px',None])}'''

# ---------- 13 프랜차이즈
road=[('1단계 직영 1호점',0,12),('2단계 직영 2 · 3호점 (다른 상권 검증)',12,24),('정보공개서 등록 (직영 1년 이상 요건)',18,21),('3단계 가맹 1~10호점',24,42),('중앙 키트 공장 (식품제조가공업)',24,36),('4단계 키트 브랜드 · 온라인 · 숍인숍',36,60)]
W=620; L=250; pw=W-L-10
X=lambda m:L+m/60*pw
rc=f'<svg viewBox="0 0 {W} {len(road)*26+30}" width="100%" {F}>'
for m in range(0,61,12): rc+=f'<line x1="{X(m):.1f}" y1="0" x2="{X(m):.1f}" y2="{len(road)*26+4}" stroke="#EEE"/><text x="{X(m):.1f}" y="{len(road)*26+20}" font-size="10" text-anchor="middle" fill="{DG}">{m//12}년</text>'
for i,(n,a,b) in enumerate(road):
    y=i*26+4; h=i in (2,4)
    rc+=f'<text x="{L-8}" y="{y+13}" font-size="11" text-anchor="end" fill="{INK}" font-weight="{700 if h else 400}">{n}</text><rect x="{X(a):.1f}" y="{y+2}" width="{X(b)-X(a):.1f}" height="15" fill="{M if h else G}"/>'
rc+='</svg>'
hq=[('로열티 (매출 2%)',88),('키트 공급 마진 (매출의 약 4%)',170),('브랜드 · 마케팅 분담금',30)]
b13=f'''  <p>안주랩은 <b class="g">‘셰프 없이 표준 키트로 운영’</b>되기 때문에 원래부터 프랜차이즈에 맞는 구조입니다. 매장 품질의 핵심이 매장 주방이 아니라 본사가 만드는 키트에 있기 때문입니다. 다만 가맹사업법상 <b>직영점을 1개 이상, 1년 이상</b> 운영해야 정보공개서를 등록하고 가맹점을 모집할 수 있으므로, 서두르지 않고 직영으로 먼저 증명합니다.</p>
  <h4 class="h4">확장 로드맵 (5년)</h4>{rc}
{tbl(['방식','내용','장점','유의점'],[
 ['직영 확장','본사가 2 · 3호점 직접 출점','품질 · 데이터 통제, 가맹 전 성공 모델 확보','본사 자금 부담 (출자 추가 필요)'],
 ['<b class="g">가맹 (권장)</b>','가맹점주가 투자 · 운영, 본사는 키트 · 브랜드 · 교육 제공','빠른 확장, 키트 공급 매출이 쌓임','정보공개서 등록, 필수품목 · 차액가맹금 공개 등 가맹사업법 준수'],
 ['숍인숍 · 키트 납품','기존 주점 · 펍에 안주랩 키트와 조리 테이블 일부만 공급','투자 적고 빠름, 키트 유통 판로','브랜드 경험이 흐려질 수 있음'],
 ['키트 리테일','먹어 본 시그니처 키트를 온라인 · 마트로 판매','매장 밖 매출, 브랜드 인지도','식품제조가공업 등 별도 인허가 · 유통 비용'] ],['110px',None,None,None])}
  <div class="trend">
    <div><h4>가맹점 1곳당 본사 월수익 (가정, 만 원)</h4>{hbars(hq,170,'',w=330,lw=150,hl=(1,))}<p class="note" style="margin-top:0">가맹점 월 매출 4,420만 원(B 모델 기본) 기준. 가맹비 · 교육비(약 1,300만 원, 1회)는 별도.</p></div>
    <div><h4>가맹점주 예상 창업비 (가정)</h4>{hbars([('시설 · 개업비',10500),('가맹비 · 교육비',1300),('보증금',5000),('예비비',3000)],10500,'',w=330,lw=110,hl=(1,))}<p class="note" style="margin-top:0">합계 약 1억 9,800만 원. 1호점 실제 비용으로 다시 산정해 정보공개서에 반영.</p></div>
  </div>
  <div class="box"><b>프랜차이즈 판단 기준</b><ul style="margin-top:4px">
    <li>직영 3곳이 서로 다른 상권에서 <b class="g">12개월 손익분기</b>를 넘기면 가맹을 시작합니다. 1곳만 성공하면 상권 운일 수 있습니다.</li>
    <li>본사 수익은 키트 공급에서 나오므로, 키트 가격이 가맹점 수익을 해치지 않게 <b>시장 가격 대비 공급가를 공개</b>합니다. 필수품목 마진 문제로 과징금 사례가 있어 특히 주의가 필요합니다.</li>
    <li>개정 가맹사업법 · 시행령(정보공개서 개편 등)의 시행 시기를 확인해 등록 시점에 맞춥니다.</li>
  </ul></div>'''

new=sec(9,'초기 사업비','INITIAL INVESTMENT','1호점 총 소요 자금은 약 <b class="g">1억 8,500만 원</b>입니다.<br>이 중 보증금 5,000만 원은 돌려받는 돈이고, 이 업태 고유 비용은 조리 · 배기 설비입니다.',b09)
new+=sec(10,'투자 구조와 이익 환급','INVESTOR RETURNS','투자자는 출자만 하고, 이익의 80%로 <b class="g">원금을 먼저 회수</b>합니다.<br>기본 시나리오에서 약 36개월, 낙관 시 약 18개월에 원금이 돌아옵니다.',b10)
new+=sec(11,'최초 론칭 방법','LAUNCH PLAN','<b class="g">팝업 테스트 → 소프트 오픈 → 정식 오픈</b> 순서로,<br>돈을 크게 쓰기 전에 ‘조리 · 사진 · 포장’ 세 가지를 먼저 검증합니다.',b11)
new+=sec(12,'출점 위치','LOCATION','1호점은 번화가가 아니라 <b class="g">2030 · 1인 가구가 많은 생활권 상권의 1층</b>입니다.<br>임대료는 이 사업에서 가장 민감한 비용입니다.',b12)
new+=sec(13,'프랜차이즈 방안','FRANCHISE','셰프 없는 표준 키트 구조는 프랜차이즈에 유리합니다.<br>다만 <b class="g">직영 3곳에서 먼저 증명</b>한 뒤 가맹으로 넓힙니다.',b13)
s=s.replace('</main>',new+'\n</main>',1)
s=s.replace('nav.toc a{display:grid','nav.toc a{display:grid').replace('padding:9px 0 9px 8px','padding:7px 0 7px 8px')
s=s.replace('<a href="#s8"><b>08</b>수익성 추정</a>','<a href="#s8"><b>08</b>수익성 추정</a>\n  <a href="#s9"><b>09</b>초기 사업비</a>\n  <a href="#s10"><b>10</b>투자 구조 · 환급</a>\n  <a href="#s11"><b>11</b>론칭 방법</a>\n  <a href="#s12"><b>12</b>출점 위치</a>\n  <a href="#s13"><b>13</b>프랜차이즈</a>')
s=s.replace('.mini{margin-top:8px}','.mini{margin-top:8px}\n.h4{font-family:Noto Sans KR;font-size:14px;margin:16px 0 6px}')
# goals table update
s=s.replace('<tr><td class="k">확장 판단</td><td>2호점 · 키트 유통</td><td>12개월 차 손익분기 도달 시 착수</td></tr>','<tr><td class="k">투자 회수</td><td>출자 원금 회수</td><td>기본 시나리오 약 36개월 (10장)</td></tr>\n    <tr><td class="k">확장 판단</td><td>직영 2 · 3호점 → 가맹</td><td>12개월 차 손익분기 도달 시 착수 (13장)</td></tr>')
# aside risk add
s=s.replace('<li>상권별 객단가 · 경쟁 술집 가격 조사</li>','<li>상권별 객단가 · 경쟁 술집 가격 조사</li>\n      <li>투자 모집 시 원금 · 확정 수익 약속 금지 (유사수신 위험)</li>\n      <li>가맹 모집 전 직영 1년 이상 운영 요건</li>')
s=s.replace('초안 v0.6 ·','초안 v0.7 ·')
refs=[('https://www.reb.or.kr/reb/cm/cntnts/cntntsView.do?mi=10335&cntntsId=1049&statId=S237220284','한국부동산원 상업용부동산 임대동향조사'),('https://www.lawtalk.co.kr/posts/178169','유사수신행위 해설(로톡)'),('https://www.lawtalk.co.kr/posts/154053','투자 권유 문구 기준(로톡)'),('https://www.easylaw.go.kr/CSP/CsmMain.laf?csmSeq=647','찾기쉬운 생활법령: 가맹사업'),('https://www.lawtimes.co.kr/news/articleView.html?idxno=226528','개정 가맹사업법(법률신문)'),('https://zdnet.co.kr/view/?no=20260730161224','가맹 정보공개 확대(ZDNet)')]
s=s.replace('<br>\n  공식 통계는 검색 요약 기준이며',' · '+' · '.join(f'<a href="{u}">{t}</a>' for u,t in refs)+'<br>\n  공식 통계는 검색 요약 기준이며',1)
s=s.replace('목표치 · 매출 구조 · 메뉴 · 수익성 추정은 기획 단계의 가정입니다.','목표치 · 매출 구조 · 메뉴 · 수익성 · 초기 사업비 · 투자 배분 · 상권 점수는 기획 단계의 가정입니다. 투자 구조와 가맹 관련 내용은 일반 정보이며 법률 자문이 아니므로, 실행 전 변호사 · 세무사 검토가 필요합니다.')
open(dst,'w').write(s)
print(rec)
