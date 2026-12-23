M='#D6246E'; G='#7F8A88'; DG='#5E6866'; LG='#CDD3D2'; INK='#1B2A2F'
F='font-family="IBM Plex Sans KR, sans-serif"'
def hb(rows,mx,w=300,lw=110,unit='',hl=(),fs=10.5,bh=13,gap=20):
    o=f'<svg viewBox="0 0 {w} {len(rows)*gap+4}" width="100%" {F}>'
    for i,(l,v) in enumerate(rows):
        y=i*gap; bw=abs(v)/mx*(w-lw-60); c=M if i in hl else G
        o+=f'<text x="{lw-6}" y="{y+bh-2}" font-size="{fs}" text-anchor="end" fill="{INK}">{l}</text><rect x="{lw}" y="{y+1}" width="{bw:.1f}" height="{bh}" fill="{c}"/><text x="{lw+bw+5:.1f}" y="{y+bh-2}" font-size="{fs}" font-weight="700" fill="{M if i in hl else INK}">{v:,}{unit}</text>'
    return o+'</svg>'
# investor curve
cash={'보수':4.3,'기본':585.7,'낙관':1330.1}; ramp=[-300,-150,0]; P=15000; ser={}; rec={}
for k,c in cash.items():
    cum=0; out=[]; r=None
    for t in range(1,61):
        cf=ramp[t-1] if t<=3 else c; sh=0.8 if cum<P else 0.5
        cum+=max(cf,0)*sh; out.append(cum)
        if r is None and cum>=P: r=t
    ser[k]=out; rec[k]=r
W,H,L,T=420,165,40,12; pw,ph=W-L-14,H-T-30; ymax=50000
X=lambda m:L+m/60*pw; Y=lambda v:T+ph-min(v,ymax)/ymax*ph
lc=f'<svg viewBox="0 0 {W} {H}" width="100%" {F}>'
for v in range(0,50001,10000): lc+=f'<line x1="{L}" y1="{Y(v):.1f}" x2="{L+pw}" y2="{Y(v):.1f}" stroke="{INK if v==0 else "#E3E6E6"}"/><text x="{L-5}" y="{Y(v)+3:.1f}" font-size="9" text-anchor="end" fill="{DG}">{str(v//10000)+"억" if v else "0"}</text>'
for m in (12,24,36,48,60): lc+=f'<text x="{X(m):.1f}" y="{T+ph+13}" font-size="9" text-anchor="middle" fill="{DG}">{m}개월</text>'
lc+=f'<line x1="{L}" y1="{Y(P):.1f}" x2="{L+pw}" y2="{Y(P):.1f}" stroke="{INK}" stroke-dasharray="4 3"/><text x="{L+3}" y="{Y(P)-4:.1f}" font-size="9.5" font-weight="700">원금 1.5억</text>'
for k,c,wd in [('보수',LG,2),('낙관',G,2),('기본',M,3)]:
    lc+=f'<polyline points="{" ".join(f"{X(i+1):.1f},{Y(v):.1f}" for i,v in enumerate(ser[k]))}" fill="none" stroke="{c}" stroke-width="{wd}"/>'
    lc+=f'<text x="{X(60)-2:.1f}" y="{Y(ser[k][-1])-5:.1f}" font-size="10" text-anchor="end" font-weight="700" fill="{c if k!="보수" else DG}">{k} {ser[k][-1]/10000:.1f}억</text>'
    if rec[k]: lc+=f'<circle cx="{X(rec[k]):.1f}" cy="{Y(P):.1f}" r="4" fill="{c}"/><text x="{X(rec[k]):.1f}" y="{Y(P)+13:.1f}" font-size="9.5" text-anchor="middle" font-weight="700" fill="{c}">{rec[k]}개월</text>'
lc+='</svg>'
# use of funds stacked
uf=[('시설 · 개업비',10500,INK,'#fff'),('보증금 (회수)',5000,G,'#fff'),('예비비',3000,LG,INK)]
st=f'<svg viewBox="0 0 420 46" width="100%" {F}>'; x=0
for n,v,c,tc in uf:
    w=v/18500*420; st+=f'<rect x="{x:.1f}" y="0" width="{w:.1f}" height="24" fill="{c}"/><text x="{x+5:.1f}" y="16" font-size="10.5" font-weight="700" fill="{tc}">{v:,}</text><text x="{x+2:.1f}" y="38" font-size="9.5" fill="{DG}">{n}</text>'; x+=w
st+='</svg>'
# scenarios op profit
sc=hb([('보수 45명/일',-146),('기본 60명/일',436),('낙관 80명/일',1180)],1180,w=300,lw=88,unit='만',hl=(1,),fs=11,bh=16,gap=24)
mk1=hb([('외식 물가 10월',2.9),('총지수 11월',2.7)],3.2,w=300,lw=100,unit='%',hl=(0,),fs=11,bh=13,gap=19)
mk2=hb([('1인 가구',36.6)],70,w=300,lw=100,unit='%',hl=(0,),fs=11,bh=13,gap=19)
mk3=hb([('밀키트 경험',63.6)],70,w=300,lw=100,unit='%',hl=(0,),fs=11,bh=13,gap=19)
mk4=hb([('편의점·마트 술',10),('주류 출고량',-5.2)],10,w=300,lw=100,unit='%',hl=(0,),fs=11,bh=13,gap=19)
html=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>안주랩 투자 요약</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;900&family=IBM+Plex+Sans+KR:wght@300;400;600&display=swap');
@page{{size:297mm 210mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'IBM Plex Sans KR';color:{INK};font-size:10.2pt;line-height:1.6;word-break:keep-all}}
.pg{{width:297mm;height:210mm;padding:12mm 14mm 10mm;position:relative;page-break-after:always;overflow:hidden}}
.top{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid {INK};padding-bottom:6px;margin-bottom:10px}}
.kick{{font-size:7.5pt;letter-spacing:2.5px;color:{M};font-weight:600}}
h1{{font-family:'Noto Sans KR';font-weight:900;font-size:21pt;line-height:1.15}}
h1 small{{font-size:11pt;font-weight:500;color:#3A4648;margin-left:8px}}
.meta{{font-size:7.5pt;color:{DG};text-align:right}}
.hero{{background:#E3E6E6;border-top:3px solid {M};padding:9px 14px;margin-bottom:10px;display:grid;grid-template-columns:1fr auto;gap:20px;align-items:center}}
.hero .t{{font-family:'Noto Sans KR';font-weight:900;font-size:14pt;line-height:1.35}}
.hero .t b{{color:{M}}}
.kp{{display:flex;gap:18px}}
.kp div{{text-align:right}} .kp .v{{font-family:'Noto Sans KR';font-weight:900;font-size:17pt;line-height:1}} .kp .v.m{{color:{M}}} .kp .l{{font-size:7.5pt;color:{DG};margin-top:2px}}
.g3{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}}
.g2{{display:grid;grid-template-columns:1.1fr 1fr;gap:16px}}
h3{{font-family:'Noto Sans KR';font-size:10.5pt;font-weight:700;border-top:1.5px solid {INK};padding-top:5px;margin-bottom:5px;display:flex;gap:6px;align-items:center}}
h3 i{{font-style:normal;color:{M};font-weight:900}}
p{{color:#3A4648;margin-bottom:4px}}
b.m{{color:{M}}}
ul{{margin-left:13px;color:#3A4648}} li{{margin-bottom:2px}}
table{{width:100%;border-collapse:collapse;font-size:8.6pt}}
th{{text-align:left;border-top:1.5px solid {INK};border-bottom:1px solid {INK};padding:3px 5px}}
td{{border-bottom:1px solid #DAD9D2;padding:3px 5px;color:#3A4648;vertical-align:top}} td.k{{color:{INK};font-weight:600;white-space:nowrap}}
.mk{{display:grid;grid-template-columns:1fr;gap:1px}} .mk h5{{font-size:8.8pt;margin-top:5px}}
.note{{font-size:7pt;color:{DG};line-height:1.45}}
.box{{background:#F1F2F2;border-left:3px solid {M};padding:6px 10px;font-size:8.6pt}}
.p2{{font-size:8.9pt;line-height:1.45}} .p2 table{{font-size:8.2pt}} .p2 td,.p2 th{{padding:2px 5px}} .p2 h3{{font-size:10pt}}
.foot{{position:absolute;left:14mm;right:14mm;bottom:6mm;font-size:6.6pt;color:{DG};border-top:1px solid #DAD9D2;padding-top:3px;display:flex;justify-content:space-between}}
.steps{{display:grid;grid-template-columns:repeat(5,1fr);gap:3px;text-align:center;margin:4px 0}}
.steps div{{background:#F1F2F2;padding:5px 2px;font-size:7.8pt;line-height:1.3}} .steps div.h{{background:#E3E6E6;border-top:2px solid {M}}} .steps b{{display:block;font-size:9pt}}
</style></head><body>

<div class="pg">
 <div class="top"><div><div class="kick">INVESTOR SUMMARY · CONFIDENTIAL DRAFT</div><h1>안주랩<small>고르고, 굽고, 찍고, 가져가는 셀프 안주 바</small></h1></div>
 <div class="meta">투자자용 요약 v0.2 · 2026. 12. 23<br>상세: 밀키트 술집 사업기획서 v1.0</div></div>
 <div class="hero"><div class="t">밀키트를 고르고 테이블에서 10분 만에 직접 만드는 술집.<br><b>셰프 없는 주방</b>으로 가성비 주점 가격에, 먹어 본 키트는 <b>집으로 판매</b>합니다.</div>
 <div class="kp"><div><div class="v">1.85억</div><div class="l">1호점 총 소요 자금</div></div><div><div class="v m">1.5억</div><div class="l">출자 모집액</div></div><div><div class="v m">약 36개월</div><div class="l">원금 회수 (기본)</div></div></div></div>
 <div class="g3">
  <div><h3><i>01</i>왜 지금인가</h3>
   <p>술은 밖보다 집에서, 회식보다 소모임으로. 외식비 부담과 간편식 품질 향상, 사진으로 자랑하는 문화가 겹쳤습니다.</p>
   <div class="mk"><div><h5>외식 물가 (전년동월비)</h5>{mk1}</div><div><h5>1인 가구 비율 (2025)</h5>{mk2}</div><div><h5>밀키트 구입 경험률</h5>{mk3}</div><div><h5>밖은 줄고 집은 늘었다</h5>{mk4}</div></div>
   <p class="note">국가데이터처 소비자물가동향 · 인구주택총조사, aT 가공식품 세분시장(2021). 주류 수치는 언론 보도(공식 통계 아님).</p>
  </div>
  <div><h3><i>02</i>무엇을 하나</h3>
   <div class="steps"><div><b>고르고</b>키트 쇼케이스</div><div><b>굽고</b>10분 조리</div><div class="h"><b>찍고</b>포토 테이블</div><div><b>마시고</b>셀프 주류</div><div><b>가져가고</b>같은 키트 포장</div></div>
   <ul><li><b>테이블 이용료 4,000원 + 키트 8,000원</b> — 정육식당 상차림비처럼 익숙한 구조. 매장과 포장이 같은 가격</li>
   <li>중앙에서 손질 · 계량한 키트로 <b>셰프 없이 운영</b> → 인건비 · 숙련도 부담 축소</li>
   <li>손님이 만든 결과물 사진이 곧 광고</li></ul>
   <h3 style="margin-top:8px"><i>03</i>왜 이길 수 있나</h3>
   <ul><li>세계적으로 같은 형태는 없음. 단, 구성 요소는 모두 검증됨: 야키니쿠 · 串家物語(직접 조리), 角打ち · Eataly(먹고 사 가기), 하이디라오(매장 → 키트 유통)</li>
   <li>국내 최근접 선례는 <b>정육식당</b>. 무인 밀키트 매장 쇠퇴(비중 12% → 2%)는 ‘경험 없이 판매만’의 한계 → 안주랩은 경험이 판매를 이끄는 구조</li></ul>
  </div>
  <div><h3><i>04</i>얼마나 버나 <span class="note" style="margin-left:auto">월 영업이익, 이용료 모델</span></h3>
   {sc}
   <table style="margin-top:4px"><tr><th></th><th>보수</th><th>기본</th><th>낙관</th></tr>
   <tr><td class="k">하루 손님</td><td>45명</td><td><b>60명</b></td><td>80명</td></tr>
   <tr><td class="k">월 매출</td><td>3,315만</td><td><b>4,420만</b></td><td>5,824만</td></tr>
   <tr><td class="k">영업이익률</td><td>−4.4%</td><td><b class="m">9.9%</b></td><td>20.3%</td></tr></table>
   <p class="note" style="margin-top:3px">손익분기 하루 약 49명. 1인 지출 23,000원, 원가율 · 인건비(월 1,140만) · 임차료(월 450만)는 가정. 외식업 평균 영업이익률 8.7%(2024, 농식품부 조사 보도)와 비슷한 수준.</p>
   <div class="box" style="margin-top:5px">가장 큰 변수는 <b class="m">손님 수</b>입니다. 손님이 15% 줄면 손익분기 아래로 떨어지므로, 오픈 전 팝업으로 수요를 먼저 검증합니다.</div>
  </div>
 </div>
 <div class="foot"><span>모든 사업 수치는 기획 단계의 가정이며 실적이 아닙니다. 원금과 수익은 보장되지 않습니다.</span><span>1 / 3</span></div>
</div>

<div class="pg p2">
 <div class="top"><div><div class="kick">INVESTMENT TERMS</div><h1 style="font-size:17pt">투자 조건과 회수 계획</h1></div><div class="meta">안주랩 투자자용 요약 v0.2</div></div>
 <div class="g2">
  <div>
   <h3><i>05</i>투자 구조 — 출자만, 원금 우선 회수</h3>
   <table><tr><th style="width:120px">구분</th><th>운영자(대표)</th><th>출자 투자자</th></tr>
   <tr><td class="k">출자</td><td>3,500만 원 + 운영</td><td><b>1억 5,000만 원</b> (예: 3명 × 5,000만)</td></tr>
   <tr><td class="k">역할</td><td>운영 총괄, 월 보고</td><td>경영 불참, 분기 회계 열람</td></tr>
   <tr><td class="k">지분 (주식회사)</td><td>50%</td><td>50% (출자 비율로 배분)</td></tr>
   <tr><td class="k">배분 — 원금 회수 전</td><td>20%</td><td><b class="m">80%</b></td></tr>
   <tr><td class="k">배분 — 회수 후</td><td>50%</td><td>50%</td></tr>
   <tr><td class="k">배분 재원 · 주기</td><td colspan="2">분기 영업현금흐름(영업이익 + 감가상각) − 운영 예비비 2,000만 원 유지분</td></tr>
   <tr><td class="k">청산 시</td><td colspan="2">잔여 재산(보증금 반환분 포함)을 지분 비율로</td></tr></table>
   <h3 style="margin-top:9px"><i>06</i>자금 사용처 (만 원, 합계 18,500)</h3>{st}
   <p class="note">시설 · 개업비 중 테이블 조리 · 배기 · 소방 1,800만 원이 이 업태 고유 비용. 보증금 5,000만 원은 회수 가능 자산. 권리금 0원 가정.</p>
   <h3 style="margin-top:8px"><i>07</i>마일스톤</h3>
   <table><tr><th style="width:110px">시기</th><th>내용</th><th>판단 기준 (가정)</th></tr>
   <tr><td class="k">M−4 ~ M−2</td><td>법인 · 출자, 상권 · 점포, 키트 6종 개발</td><td>원가율 38% 이하</td></tr>
   <tr><td class="k">M−2</td><td><b>팝업 테스트 2~4주</b></td><td>재방문 의향 60%↑, 포장 20%↑ — 미달 시 계약 전 수정</td></tr>
   <tr><td class="k">M0</td><td>1호점 오픈 (생활권 상권 1층, 30평 · 40석)</td><td>하루 45명 → 60명</td></tr>
   <tr><td class="k">M12</td><td>손익 점검 → 직영 2 · 3호점</td><td>손익분기(하루 49명) 돌파</td></tr>
   <tr><td class="k">2~3년 차</td><td>정보공개서 등록 → 가맹 · 키트 유통</td><td>직영 1년 이상(법정 요건), 직영 3곳 흑자</td></tr></table>
  </div>
  <div>
   <h3><i>08</i>투자자 누적 배분 추정</h3>{lc}
   <table><tr><th>시나리오</th><th>원금 회수</th><th>5년 누적 배분</th><th>5년 배수</th></tr>
   <tr><td class="k">보수 (45명)</td><td><b>5년 내 회수 못 함</b></td><td>{ser["보수"][-1]:,.0f}만 원</td><td>{ser["보수"][-1]/P:.2f}배</td></tr>
   <tr><td class="k">기본 (60명)</td><td><b class="m">약 {rec["기본"]}개월</b></td><td>{ser["기본"][-1]:,.0f}만 원</td><td>{ser["기본"][-1]/P:.2f}배</td></tr>
   <tr><td class="k">낙관 (80명)</td><td>약 {rec["낙관"]}개월</td><td>{ser["낙관"][-1]:,.0f}만 원</td><td>{ser["낙관"][-1]/P:.2f}배</td></tr></table>
   <p class="note" style="margin-top:3px">오픈 1~3개월 손실은 예비비로 충당 가정. 세금 · 법인 비용 · 보증금 반환분 제외. 가맹 확장에 따른 추가 가치는 반영하지 않음.</p>
   <h3 style="margin-top:8px"><i>09</i>주요 위험과 대응</h3>
   <table><tr><th style="width:110px">위험</th><th>대응</th></tr>
   <tr><td class="k">수요 부족</td><td>팝업 검증 후 계약, 생활권 1층 · 2030 · 1인 가구 밀집 상권</td></tr>
   <tr><td class="k">임대료 · 비용 상승</td><td>권리금 최소, 배기 설비 있는 폐점 매장 인수, 핵심 번화가 회피</td></tr>
   <tr><td class="k">이용료 거부감</td><td>포함 항목(소스바 · 그릇 · 웰컴 안주) 표시, 초기 A/B 테스트</td></tr>
   <tr><td class="k">키트 원가 · 폐기</td><td>시그니처 6종 집중, 시즌 키트 소량, 포장 판매로 재고 회전</td></tr>
   <tr><td class="k">인허가 · 안전</td><td>매장 · 포장 · 온라인 판매별 영업 신고 사전 확인, 인덕션 · 배기 · 소방 기준 준수</td></tr></table>
   <div class="box" style="margin-top:7px"><b>투자 유의사항</b> — 이 자료는 투자 권유가 아닌 사업 검토용 초안입니다. <b class="m">원금과 수익은 보장되지 않으며</b>, 보수 시나리오처럼 원금을 잃을 수 있습니다. 배분은 실제 발생한 이익에서만 이루어집니다. 출자 계약은 주식회사 지분 투자와 주주 간 계약을 기본으로 하며, 체결 전 변호사 · 세무사 검토를 거칩니다.</div>
  </div>
 </div>
 <div class="foot"><span>출처: 국가데이터처 소비자물가동향(2026.10~11) · 2025 인구주택총조사 · aT 가공식품 세분시장 보고서 · 농식품부 외식업체 경영실태조사 보도 · 언론 보도(주류 · 무인점포). 사업 수치는 가정.</span><span>2 / 3</span></div>
</div>
</body></html>'''
seoul=open('map_seoul.svg').read(); gw=open('map_gwanak.svg').read()
P3='\n<div class="pg p2">\n <div class="top"><div><div class="kick">LOCATION PLAN</div><h1 style="font-size:17pt">출점 계획 — 어디에 여나</h1></div><div class="meta">안주랩 투자자용 요약 v0.2</div></div>\n <div class="g2" style="grid-template-columns:1.25fr 1fr">\n  <div><h3><i>10</i>서울 추천 출점 지도</h3><div style="border:1px solid #DAD9D2">{SEOUL}</div>\n   <table style="margin-top:6px"><tr><th style="width:26px">순위</th><th style="width:150px">상권</th><th>이유</th><th style="width:90px">역할</th></tr>\n   <tr><td class="k"><b class="m">1</b></td><td><b class="m">관악 · 서울대입구 · 샤로수길</b></td><td>1인 가구 비율 서울 최고 수준(보도 약 63~64%), 대학생 · 사회초년생, 골목 음식 상권</td><td><b class="m">1호점</b></td></tr>\n   <tr><td class="k"><b class="m">2</b></td><td><b class="m">마포 · 망원 · 합정</b></td><td>2030 소모임 · SNS 노출, 홍대 메인보다 낮은 임대료</td><td>1호점 대안 · 2호점</td></tr>\n   <tr><td class="k">3</td><td>광진 · 건대입구</td><td>대학가 + 환승역, 주점 수요 큼 (경쟁도 큼)</td><td>2호점</td></tr>\n   <tr><td class="k">4</td><td>영등포 · 문래</td><td>직장인 + 감성 골목, 임대료 중간</td><td>3호점</td></tr>\n   <tr><td class="k">5</td><td>성동 · 성수</td><td>화제성 최고, 임대료 높음 → 홍보용</td><td>확장기 플래그십</td></tr>\n   <tr><td class="k">✕</td><td>강남역 · 홍대 메인</td><td>임대료 · 권리금 과다, 대형 주점 밀집</td><td>비추천</td></tr></table>\n  </div>\n  <div><h3><i>11</i>1호점 후보: 서울대입구역 · 샤로수길</h3><div style="border:1px solid #DAD9D2">{GWANAK}</div>\n   <h3 style="margin-top:8px"><i>12</i>왜 생활권 골목 1층인가</h3>\n   <ul><li><b>임대료가 가장 민감한 비용</b> — 임차료가 50% 오르면 기본 시나리오 월 영업이익이 436만 → 약 211만 원으로 절반 이하</li>\n   <li>역 도보 5~7분 골목 1층: 큰길보다 임대료는 낮고, 샤로수길 2030 유동 인구는 그대로</li>\n   <li>원룸 · 오피스텔 주거지와 가까워 <b class="m">포장 키트 수요</b> 기대</li>\n   <li>점포 조건: 25~35평 · 배기 덕트 · 전기 용량 · 권리금 최소</li></ul>\n   <div class="box" style="margin-top:6px">계약 전 <b class="m">현장 실사</b>(평일 · 주말 저녁 유동 인구, 반경 300m 주점 수 · 객단가, 1층 임대 시세 3곳 이상)를 거쳐 최종 점포를 정합니다.</div>\n  </div>\n </div>\n <div class="foot"><span>지도 © OpenStreetMap contributors (ODbL). 표시 위치는 상권의 대략 위치이며 특정 점포가 아닙니다. 1인 가구 비율은 언론 보도 수치, 상권 평가는 정성 판단.</span><span>3 / 3</span></div>\n</div>\n</body></html>'
html=html.replace('</body></html>','')+P3.replace('{SEOUL}',seoul).replace('{GWANAK}',gw)
open('ir.html','w').write(html)
