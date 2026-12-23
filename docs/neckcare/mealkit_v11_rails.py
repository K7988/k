import re,sys
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
M='#D6246E'; G='#7F8A88'; DG='#5E6866'; LG='#CDD3D2'; INK='#1B2A2F'
F='font-family="IBM Plex Sans KR, sans-serif"'
def hb(rows,mx,unit='',hl=(),lw=128,w=340,neg=False,fmt=None):
    o=f'<svg viewBox="0 0 {w} {len(rows)*24+4}" width="100%" {F}>'
    base=lw+(70 if neg else 0); span=w-base-62
    if neg: o+=f'<line x1="{base}" y1="0" x2="{base}" y2="{len(rows)*24}" stroke="{INK}"/>'
    for k,(l,v) in enumerate(rows):
        y=k*24; bw=abs(v)/mx*span; c=M if k in hl else G
        x=base if v>=0 else base-bw
        t=fmt(v) if fmt else f'{v:,}{unit}'
        o+=f'<text x="{lw-6}" y="{y+15}" font-size="11" text-anchor="end" fill="{INK}">{l}</text><rect x="{x:.1f}" y="{y+4}" width="{max(bw,1.5):.1f}" height="14" fill="{c}"/>'
        o+=f'<text x="{(base+bw+5) if v>=0 else (x-4):.1f}" y="{y+15}" font-size="11" font-weight="700" text-anchor="{"start" if v>=0 else "end"}" fill="{M if k in hl else INK}">{t}</text>'
    return o+'</svg>'
def line(pts,ymin,ymax,unit='',hl_last=True,w=340,h=130,ref=None):
    L,T,R,B=34,14,14,22; pw,ph=w-L-R,h-T-B
    X=lambda k:L+k*(pw/(len(pts)-1)); Y=lambda v:T+ph-(v-ymin)/(ymax-ymin)*ph
    o=f'<svg viewBox="0 0 {w} {h}" width="100%" {F}><line x1="{L}" y1="{T+ph}" x2="{L+pw}" y2="{T+ph}" stroke="{INK}"/>'
    if ref: o+=f'<line x1="{L}" y1="{Y(ref[0]):.1f}" x2="{L+pw}" y2="{Y(ref[0]):.1f}" stroke="{DG}" stroke-dasharray="3 3"/><text x="{L+pw}" y="{Y(ref[0])-4:.1f}" font-size="9.5" text-anchor="end" fill="{DG}">{ref[1]}</text>'
    o+=f'<polyline points="{" ".join(f"{X(k):.1f},{Y(v):.1f}" for k,(l,v) in enumerate(pts))}" fill="none" stroke="{G}" stroke-width="2"/>'
    for k,(l,v) in enumerate(pts):
        last=k==len(pts)-1 and hl_last; c=M if last else G
        o+=f'<circle cx="{X(k):.1f}" cy="{Y(v):.1f}" r="{4.5 if last else 3.5}" fill="{c}"/><text x="{X(k):.1f}" y="{Y(v)-7:.1f}" font-size="10.5" text-anchor="middle" font-weight="700" fill="{c if last else INK}">{v:,}{unit}</text><text x="{X(k):.1f}" y="{h-6}" font-size="9.5" text-anchor="middle" fill="{DG}">{l}</text>'
    return o+'</svg>'
def card(t,body,src,tag=''):
    return f'<div class="card"><h3>{t}{tag}</h3>{body}<div class="src">{src}</div></div>'
def kpis(items):
    return '<div class="kpis">'+''.join(f'<div class="kpi"><div class="v{" g" if h else ""}">{v}</div><div class="l">{l}</div><div class="s">{sub}</div></div>' for v,l,sub,h in items)+'</div>'
OFF='<span class="ofc">공식</span>'; PRS='<span class="prs">보도</span>'; EST='<span class="tag">가정</span>'
# extract old aside cards
i=s.index('<aside>'); j=s.index('</aside>')+len('</aside>')
old=s[i:j].split('<div class="card">')[1:]
def oc(k): 
    c='<div class="card">'+old[k]; return c[:c.rfind('</div>')+6] if k==len(old)-1 else c
oldc=['<div class="card">'+c.rsplit('</div>',1)[0] if k==len(old)-1 else '<div class="card">'+c for k,c in enumerate(old)]
s=s[:i]+s[j:]
R={}
R[1]=[card('밖에서 마시는 술은 줄고',hb([('2018년 이후 최저',298.8)],400,'만 kL',hl=(0,))+hb([('2024 출고량',315.1),('2025 출고량',298.8)],400,'만 kL',hl=(1,)),f'{OFF} 국세청 국세통계(보도 인용) · 2025년 주류 출고량 298만 7,726kL, 전년 대비 −5.2%'),
 card('술집 수도 줄었다',hb([('호프주점 2024.8',21401),('호프주점 2025.8',19507),('간이주점 2024.8',8492),('간이주점 2025.8',7775)],24000,'곳',hl=(1,3)),f'{OFF} 국세청 국세통계(보도 인용) · 호프 −8.9%, 간이주점 −8.5%. 2020년 11월 3만 곳 아래로'),
 card('대신 집에서, 혼자서',hb([('홈술을 트렌드로',54.2),('혼술을 트렌드로',52.2)],70,'%',hl=(0,)),f'{OFF} 농식품부 · aT 2025 주류산업정보 실태조사(성인 2,000명). 월평균 음주 8.8일(2023년 9.0일)')]
R[2]=[card('외식업 수익성은 낮아지는 중',line([('5년 전',12.0),('2024',8.7)],0,15,'%'),f'{OFF} 농식품부 2025 외식업체 경영실태조사(보도 인용) · 매출은 5년 새 41% 늘었지만 영업이익률 하락'),
 card('비용 압박: 재료 + 인건비 비중',hb([('일반음식점 평균',71.6),('안주랩 목표',66.2)],80,'%',hl=(1,)),f'{PRS} 일반음식점 식재료비 · 인건비 비중(SBS Biz, 경영실태조사 분석) · {EST} 안주랩 목표'),
 card('12개월 목표 한눈에',kpis([('−20~30%','1인 객단가','인근 술집 대비',True),('10분','조리 시간','실패 문의 5% 미만',False),('15~20%','포장 매출 비중','매장 밖 매출',True),('40%↑','3개월 재방문','',False)]),f'{EST} 기획 목표치')]
R[3]=[oldc[0].replace('<h3>','<h3>').rsplit('</div>',1)[0]+'</div>', oldc[2].rsplit('</div>',1)[0]+'</div>',
 card('SNS는 매일 쓰는 도구',hb([('SNS 매일 이용',56.6)],70,'%',hl=(0,)),f'{OFF} 과기정통부 2025 부가통신사업 실태조사(보도 인용) · 국내 SNS 이용 1위 인스타그램')]
R[4]=[card('주점업 체감 경기는 가장 약한 편',line([('25.1Q',64.60),('25.3Q',69.85),('25.4Q',67.14)],50,90,'',ref=(78.82,'외식 전체 26.2Q 78.82')),f'{OFF} aT 외식산업 경기동향지수(보도 인용) · 100 미만은 악화 응답이 많음'),
 card('원가 압박은 계속된다',hb([('26.3Q 원가 전망',130.22),('26.2Q 원가 전망',126.00)],140,'',hl=(0,)),f'{OFF} aT 외식산업 경기동향지수 · 식재료 원가 전망지수(100 초과 = 상승 전망) → 키트 표준화 · 폐기 관리가 핵심'),
 oldc[5].rsplit('</div>',1)[0]+'</div>']
R[5]=[oldc[3].rsplit('</div>',1)[0]+'</div>', oldc[4].rsplit('</div>',1)[0]+'</div>',
 card('1인 지출 비교',hb([('안주랩 (B 모델)',23000),('목표: 일반 술집 대비',30000)],32000,'원',hl=(0,)),f'{EST} 일반 술집 1인 3만 원 가정 대비 약 23% 낮음')]
R[6]=[card('레퍼런스 규모',kpis([('100곳+','Yakiniku Like','일본 · 아시아 1인 그릴',True),('+39%','셀프 탭 주류 매출','업체 주장, 검증 아님',False)]),f'{PRS} Rappler · FSR 보도 · 기준 시점 상이'),
 card('국내 선례의 가격',hb([('정육식당 상차림 A',6000),('정육식당 상차림 B',7000),('마트 조리비',8000),('안주랩 이용료',4000)],9000,'원',hl=(3,)),f'{PRS} 매장 소개 기사 · 블로그(요금은 변동 가능)')]
R[7]=[card('창업 자체가 줄고 있다',hb([('음식업 가동사업자',79.9),('음식업 신규 창업',13.0)],90,'만',hl=(1,)),f'{OFF} 국세청 국세통계(보도 인용) · 2025년 가동 −1.9%, 신규 창업 −13.6%(2011년 이후 최대 감소)'),
 card('편의점은 술 파는 곳',hb([('편의점 주류 매출 비중',19.3),('편의점·마트 주류 +',10)],25,'%',hl=(0,)),f'{PRS} 편의점 카테고리 분석(담배 제외) · 머니투데이 1~11월 분석')]
R[8]=[card('업계 평균과 비교',hb([('외식업 평균 (2024)',8.7),('안주랩 A 모델',7.7),('안주랩 B 모델',9.9)],12,'%',hl=(2,)),f'{OFF} 농식품부 경영실태조사(보도 인용) · {EST} 안주랩 수치'),
 card('손익분기',kpis([('52명','A 모델','하루 손님',False),('49명','B 모델','하루 손님',True)]),f'{EST} 08장 계산')]
R[9]=[card('총 소요 자금 구성',hb([('시설 · 개업비',10500),('보증금 (회수)',5000),('예비비',3000)],11000,'만',hl=(1,)),f'{EST} 09장 산출 · 보증금은 계약 종료 시 반환'),
 card('상가 임대 시장 (2026년 2분기)',hb([('전국 상가',-0.03),('전국 소규모 상가',-0.14),('서울 상가',0.46)],0.6,'%',hl=(1,),neg=True,fmt=lambda v:f'{v:+.2f}%'),f'{OFF} 한국부동산원 상업용부동산 임대동향조사(보도 인용) · 임대가격지수 전기 대비 · 소규모 상가 약세 → 임대 협상 여지')]
R[10]=[card('투자자 원금 회수',kpis([('약 36개월','기본 (60명)','5년 1.50배',True),('약 18개월','낙관 (80명)','5년 2.93배',False),('회수 불가','보수 (45명)','5년 0.01배',False),('1.5억','출자 모집액','3명 × 5,000만',False)]),f'{EST} B 이용료 모델 · 우선 회수형 80/50'),
 card('법적 체크',('<ul class="rl"><li>원금 · 확정 수익 약속 금지 (유사수신)</li><li>소수 지인 한정, 공개 모집 · 소개 수당 금지</li><li>주식회사 지분 + 주주 간 계약</li><li>계약 전 변호사 · 세무사 검토</li></ul>'),f'{PRS} 법률 해설(로톡) · 일반 정보이며 법률 자문 아님')]
R[11]=[card('오픈 시점의 외식 경기',hb([('26.2Q 현재',78.82),('26.3Q 전망',84.08)],100,'',hl=(1,)),f'{OFF} aT 외식산업 경기동향지수 · 완만한 회복 흐름이지만 100 미만'),
 card('팝업 통과 기준',kpis([('60%↑','재방문 의향','',True),('20%↑','포장 구매','',True),('100건↑','SNS 게시물','',False),('5% 미만','조리 실패','',False)]),f'{EST} 11장 론칭 기준')]
R[12]=[card('1인 가구 비율',hb([('전국 (2025)',36.6),('서울 (2025)',40.5),('관악구',64.0)],70,'%',hl=(2,)),f'{OFF} 2025 인구주택총조사(전국 · 서울) · {PRS} 관악구는 서울신문 보도(기준 시점 상이)'),
 card('뜨는 상권은 임대료도 오른다',hb([('서울 상가',0.46),('종로',1.28),('뚝섬 (성수 인접)',2.55),('명동',3.19)],3.5,'%',hl=(2,),fmt=lambda v:f'+{v:.2f}%'),f'{OFF} 한국부동산원 2026년 2분기 임대가격지수(보도 인용) · 성수를 1호점이 아닌 확장기 후보로 둔 이유'),
 card('후보지 검증에 쓸 공식 데이터',('<ul class="rl"><li>소상공인 상권정보시스템: 업종 밀도 · 매출 추정</li><li>서울 열린데이터광장: 생활인구 (시간대별)</li><li>한국부동산원 R-ONE: 소규모 상가 임대료</li><li>KOSIS: 자치구별 1인 가구</li></ul>'),'실사 단계에서 수치 확인')]
R[13]=[card('가맹 요건 타임라인',kpis([('1년↑','직영 운영','정보공개서 등록 전',True),('14일','숙려 기간','정보공개서 제공 후',False)]),f'{OFF} 가맹사업법 · 찾기쉬운 생활법령'),
 card('가맹점 1곳당 본사 월수익',hb([('로열티 2%',88),('키트 공급 마진',170),('마케팅 분담금',30)],180,'만',hl=(1,)),f'{EST} 가맹점 월 매출 4,420만 원 기준')]
# wrap each section
for n in range(1,14):
    a=s.index(f'<section id="s{n}">'); b=s.index('</section>',a)
    sec=s[a:b]
    h_end=sec.index('</div>',sec.index('<div class="sh">'))+6
    head=sec[:h_end]; body=sec[h_end:]
    rail='<aside class="rail"><div class="rt">근거 데이터</div>'+''.join(R[n])+'</aside>'
    new=head+'\n<div class="sbody"><div class="sc">'+body+'</div>'+rail+'</div>\n'
    s=s[:a]+new+s[b:]
css='''.grid{display:grid;grid-template-columns:190px 1fr;gap:40px;align-items:start}
.sbody{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:36px;align-items:start}
aside.rail{border-left:1px solid var(--hair);padding-left:22px;position:sticky;top:14px}
aside.rail .rt{font-size:10.5px;letter-spacing:2px;color:var(--mute);margin-bottom:4px}
aside.rail .card{padding:10px 0 12px;margin-bottom:4px}
aside.rail .card h3{font-size:13px}
.src{font-size:10.3px;color:var(--mute);line-height:1.5;margin-top:4px}
.ofc,.prs{display:inline-block;font-size:9.5px;font-weight:700;padding:0 5px;border-radius:3px;margin-right:3px;vertical-align:1px}
.ofc{background:var(--ink);color:#fff}.prs{border:1px solid var(--cg);color:var(--mute)}
ul.rl{margin:4px 0 0 16px;font-size:12px;color:var(--sub)} ul.rl li{margin-bottom:2px}
.kpi .v{font-size:21px}'''
s=re.sub(r'\.grid\{display:grid;grid-template-columns:190px 1fr 380px;gap:40px;align-items:start\}',css.replace('\\','\\\\'),s)
s=s.replace('@media (max-width:1100px){.grid{grid-template-columns:170px 1fr}aside{grid-column:2}}','@media (max-width:1200px){.sbody{grid-template-columns:1fr}aside.rail{position:static;border-left:none;padding-left:0;border-top:1px solid var(--hair)}}')
s=s.replace('.wrap{max-width:1440px','.wrap{max-width:1560px')
s=s.replace('기획서 v1.0 ·','기획서 v1.1 ·')
# legend for badges in header lead
s=s.replace('<div class="meta">기획서 v1.1','<div class="meta"><span class="ofc">공식</span>공공기관 통계 · <span class="prs">보도</span>언론 · 업계 자료 · <span class="tag">가정</span>기획 가정치<br>기획서 v1.1')
refs=[('https://www.fnnews.com/news/202610080610338488','호프 · 간이주점 사업자 수(파이낸셜뉴스)'),('https://biz.newdaily.co.kr/site/data/html/2026/07/16/2026071600088.html','외식산업 경기동향지수 2026 2Q(뉴데일리)'),('https://biz.newdaily.co.kr/site/data/html/2026/02/13/2026021300088.amp.html','주점업 경기지수 2025(뉴데일리)'),('https://openads.co.kr/content/contentDetail?contsId=18534','2025 주류산업정보 실태조사 요약'),('https://www.newsis.com/view/NISX20260630_0003688944','음식업 가동 · 신규 사업자(뉴시스)'),('https://biz.sbs.co.kr/amp/article/20000325586','2026 2Q 상가 임대동향(SBS Biz)'),('https://v.daum.net/v/20260603151821377','부가통신사업 실태조사 SNS'),('https://www.newsis.com/view/NISX20260328_0003567838','외식업 영업이익률 · 식재료비(뉴시스)')]
s=s.replace('<br>\n  지도 ©',' · '+' · '.join(f'<a href="{u}">{t}</a>' for u,t in refs)+'<br>\n  지도 ©',1)
open(dst,'w').write(s)
print('ok',len(s)//1024)
