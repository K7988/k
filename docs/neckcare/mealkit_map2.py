import math,json,base64,sys
sys.argv=['x']; exec(open('mapmk.py').read().split("m1=build")[0])
m1=build('map_seoul2',37.455,126.86,37.605,127.10,13)
m2=build('map_anam',37.5815,127.0205,37.5915,127.0375,17)
json.dump({'seoul':m1,'anam':m2},open('mapmeta2.json','w'))
M='#D6246E'; INK='#1B2A2F'; CH='#3A4648'; G='#7F8A88'
F='font-family="IBM Plex Sans KR, Noto Sans KR, sans-serif"'
def px(m,lat,lon):
    x,y=deg2num(lat,lon,m['z']); return (x-m['x0'])*256,(y-m['y0'])*256
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
m=m1; W,H=m['w'],m['h']
top=[(1,'안암 · 고려대',37.5863,127.0292,'1호점 1순위 · 점수 79',(-60,120,'end')),
     (2,'광진 · 건대입구',37.5404,127.0692,'1호점 대안 · 2호점 · 63',(-40,96,'end')),
     (3,'관악 · 서울대입구 · 샤로수길',37.4790,126.9545,'3순위 · 42',(36,64,'start'))]
oth=[('신촌 57',37.5550,126.9368,1),('대학로 56',37.5822,127.0019,1),('회기 49',37.5895,127.0575,1),('성수 36',37.5446,127.0557,-1),('망원·합정 23',37.5545,126.9105,-1),('문래 19',37.5180,126.8947,1)]
avoid=[('강남역',37.4979,127.0276),('홍대 메인',37.5572,126.9245)]
s=f'<svg viewBox="0 0 {W} {H}" width="100%" {F} style="display:block"><image href="data:image/jpeg;base64,{b64("map_seoul2.jpg")}" x="0" y="0" width="{W}" height="{H}"/>'
for n,la,lo,sd in oth:
    x,y=px(m,la,lo); w=len(n)*19+16; bx=x+16 if sd>0 else x-16-w
    s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="12" fill="{G}"/><rect x="{bx:.0f}" y="{y-18:.0f}" width="{w}" height="34" rx="3" fill="#fff" fill-opacity=".9"/><text x="{bx+8:.0f}" y="{y+8:.0f}" font-size="24" fill="{CH}">{n}</text>'
for n,la,lo in avoid:
    x,y=px(m,la,lo); oy=60 if n=='홍대 메인' else 0
    s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="16" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="5 4"/><line x1="{x-9:.0f}" y1="{y-9:.0f}" x2="{x+9:.0f}" y2="{y+9:.0f}" stroke="{INK}" stroke-width="3"/><text x="{x-22:.0f}" y="{y+9+oy:.0f}" font-size="24" fill="{INK}" text-anchor="end">{n} ✕</text>'
for r,n,la,lo,role,(dx,dy,anc) in top:
    x,y=px(m,la,lo); c=M if r==1 else (M if r==2 else CH)
    s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{70 if r==1 else 52}" fill="{c}" fill-opacity="0.13" stroke="{c}" stroke-width="2"/><circle cx="{x:.0f}" cy="{y:.0f}" r="26" fill="{c}"/><text x="{x:.0f}" y="{y+11:.0f}" font-size="32" font-weight="700" fill="#fff" text-anchor="middle">{r}</text>'
    tx=x+dx; ty=y+dy; w=max(len(n),len(role))*27+28; bx=tx-8 if anc=='start' else tx-w+8
    s+=f'<rect x="{bx:.0f}" y="{ty-34:.0f}" width="{w}" height="78" rx="3" fill="#fff" fill-opacity="0.95" stroke="{c}"/><text x="{tx:.0f}" y="{ty:.0f}" font-size="29" font-weight="700" fill="{c}" text-anchor="{anc}">{n}</text><text x="{tx:.0f}" y="{ty+32:.0f}" font-size="23" fill="{INK}" text-anchor="{anc}">{role}</text>'
s+=f'<rect x="0" y="{H-40}" width="{W}" height="40" fill="#fff" fill-opacity="0.85"/><text x="10" y="{H-12}" font-size="22" fill="#5E6866">지도 © OpenStreetMap contributors (ODbL) · 숫자는 상권 데이터 종합 점수(100점) · 위치는 상권 대략 위치</text></svg>'
open('map_seoul2.svg','w').write(s)
m=m2; W,H=m['w'],m['h']
st=px(m,37.5863,127.0292)
mpp=156543.03*math.cos(math.radians(37.586))/2**17; r400=400/mpp
s=f'<svg viewBox="0 0 {W} {H}" width="100%" {F} style="display:block"><image href="data:image/jpeg;base64,{b64("map_anam.jpg")}" x="0" y="0" width="{W}" height="{H}"/>'
s+=f'<circle cx="{st[0]:.0f}" cy="{st[1]:.0f}" r="{r400:.0f}" fill="{M}" fill-opacity="0.08" stroke="{M}" stroke-width="3" stroke-dasharray="10 7"/>'
s+=f'<rect x="{st[0]-14:.0f}" y="{st[1]-14:.0f}" width="28" height="28" fill="{INK}"/><text x="{st[0]:.0f}" y="{st[1]+9:.0f}" font-size="22" font-weight="700" fill="#fff" text-anchor="middle">M</text>'
s+=f'<rect x="{st[0]+24:.0f}" y="{st[1]-30:.0f}" width="300" height="56" rx="3" fill="#fff" stroke="{INK}"/><text x="{st[0]+38:.0f}" y="{st[1]+8:.0f}" font-size="28" font-weight="700" fill="{INK}">6호선 안암역</text>'
s+=f'<text x="{st[0]:.0f}" y="{st[1]+r400+38:.0f}" font-size="26" font-weight="700" fill="{M}" text-anchor="middle">역 반경 400m (도보 약 6분)</text>'
s+=f'<rect x="0" y="{H-40}" width="{W}" height="40" fill="#fff" fill-opacity="0.85"/><text x="10" y="{H-12}" font-size="22" fill="#5E6866">지도 © OpenStreetMap contributors (ODbL) · 후보 구역은 현장 실사로 확정</text></svg>'
open('map_anam.svg','w').write(s)
print(m1,m2)
