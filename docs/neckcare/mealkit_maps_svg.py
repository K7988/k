import json,base64,math
M='#D6246E'; INK='#1B2A2F'; G='#7F8A88'
F='font-family="IBM Plex Sans KR, sans-serif"'
meta=json.load(open('mapmeta.json'))
def px(m,lat,lon):
    n=2**m['z']; x=(lon+180)/360*n; y=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
    return (x-m['x0'])*256,(y-m['y0'])*256
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
m=meta['seoul']; W,H=m['w'],m['h']
rec=[(1,'관악 · 서울대입구 · 샤로수길',37.4790,126.9545,'1호점'),(2,'마포 · 망원 · 합정',37.5545,126.9105,'1호점 대안 / 2호점'),(3,'광진 · 건대입구',37.5404,127.0692,'2호점'),(4,'영등포 · 문래',37.5180,126.8947,'3호점'),(5,'성동 · 성수',37.5446,127.0557,'확장기 플래그십')]
avoid=[('강남역',37.4979,127.0276),('홍대 메인',37.5572,126.9245)]
s=f'<svg viewBox="0 0 {W} {H}" width="100%" {F} style="display:block"><image href="data:image/jpeg;base64,{b64("map_seoul.jpg")}" x="0" y="0" width="{W}" height="{H}"/>'
for n,la,lo in avoid:
    x,y=px(m,la,lo)
    s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="20" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 4"/><line x1="{x-11:.0f}" y1="{y-11:.0f}" x2="{x+11:.0f}" y2="{y+11:.0f}" stroke="{INK}" stroke-width="3"/><rect x="{x+24:.0f}" y="{y-22+(-115 if n=='홍대 메인' else 0):.0f}" width="{len(n)*30+135}" height="42" rx="3" fill="#fff" stroke="{INK}"/><text x="{x+32:.0f}" y="{y+9+(-115 if n=='홍대 메인' else 0):.0f}" font-size="28" fill="{INK}">{n} · 비추천</text>'
for r,n,la,lo,role in rec:
    x,y=px(m,la,lo); c=M if r<=2 else '#3A4648'
    s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{70 if r==1 else 52}" fill="{c}" fill-opacity="0.13" stroke="{c}" stroke-width="2"/><circle cx="{x:.0f}" cy="{y:.0f}" r="26" fill="{c}"/><text x="{x:.0f}" y="{y+11:.0f}" font-size="32" font-weight="700" fill="#fff" text-anchor="middle">{r}</text>'
    dx,dy,anc={1:(34,62,'start'),2:(36,-44,'start'),3:(80,104,'end'),4:(36,58,'start'),5:(-36,-62,'end')}[r]
    tx=x+dx; ty=y+dy
    w=max(len(n),len(role))*28+28
    bx = tx-8 if anc=='start' else tx-w+8
    s+=f'<rect x="{bx:.0f}" y="{ty-34:.0f}" width="{w}" height="78" rx="3" fill="#fff" fill-opacity="0.94" stroke="{c}"/><text x="{tx:.0f}" y="{ty:.0f}" font-size="29" font-weight="700" fill="{c}" text-anchor="{anc}">{n}</text><text x="{tx:.0f}" y="{ty+32:.0f}" font-size="23" fill="{INK}" text-anchor="{anc}">{role}</text>'
s+=f'<rect x="0" y="{H-40}" width="{W}" height="40" fill="#fff" fill-opacity="0.85"/><text x="10" y="{H-12}" font-size="22" fill="#5E6866">지도 © OpenStreetMap contributors (ODbL) · 표시 위치는 상권 대략 위치이며 특정 점포가 아님</text></svg>'
open('map_seoul.svg','w').write(s)
m=meta['gwanak']; W,H=m['w'],m['h']
st=px(m,37.4812,126.9527); sh=px(m,37.4790,126.9556)
mpp=156543.03*math.cos(math.radians(37.48))/2**17; r400=400/mpp
g=f'<svg viewBox="0 0 {W} {H}" width="100%" {F} style="display:block"><image href="data:image/jpeg;base64,{b64("map_gwanak.jpg")}" x="0" y="0" width="{W}" height="{H}"/>'
g+=f'<circle cx="{st[0]:.0f}" cy="{st[1]:.0f}" r="{r400:.0f}" fill="{M}" fill-opacity="0.07" stroke="{M}" stroke-width="3" stroke-dasharray="10 7"/>'
g+=f'<ellipse cx="{sh[0]:.0f}" cy="{sh[1]:.0f}" rx="210" ry="120" transform="rotate(-25 {sh[0]:.0f} {sh[1]:.0f})" fill="{M}" fill-opacity="0.18" stroke="{M}" stroke-width="3"/>'
g+=f'<rect x="{st[0]-14:.0f}" y="{st[1]-14:.0f}" width="28" height="28" fill="{INK}"/><text x="{st[0]:.0f}" y="{st[1]+8:.0f}" font-size="26" fill="#fff" text-anchor="middle" font-weight="700">M</text>'
g+=f'<rect x="{st[0]-360:.0f}" y="{st[1]-95:.0f}" width="330" height="60" rx="3" fill="#fff" stroke="{INK}"/><text x="{st[0]-348:.0f}" y="{st[1]-54:.0f}" font-size="30" font-weight="700" fill="{INK}">2호선 서울대입구역</text>'
g+=f'<rect x="{sh[0]+60:.0f}" y="{sh[1]+130:.0f}" width="440" height="100" rx="3" fill="#fff" stroke="{M}"/><text x="{sh[0]+74:.0f}" y="{sh[1]+170:.0f}" font-size="32" font-weight="700" fill="{M}">샤로수길 일대 (후보 구역)</text><text x="{sh[0]+74:.0f}" y="{sh[1]+208:.0f}" font-size="25" fill="{INK}">골목 1층 · 25~35평 · 권리금 최소</text>'
g+=f'<text x="{st[0]-r400*0.55:.0f}" y="{st[1]+r400+40:.0f}" font-size="26" fill="{M}" font-weight="700">역 반경 400m (도보 약 6분)</text>'
g+=f'<rect x="0" y="{H-40}" width="{W}" height="40" fill="#fff" fill-opacity="0.85"/><text x="10" y="{H-12}" font-size="22" fill="#5E6866">지도 © OpenStreetMap contributors (ODbL) · 구역은 대략 표시</text></svg>'
open('map_gwanak.svg','w').write(g)
