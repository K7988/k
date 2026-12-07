# SVG chart helpers in the Jeonju report style
NAVY='#2b3448'; MAG='#d6246e'; GOLD='#b8952f'; GRID='#e3e6ec'; TXT='#3a4150'; SUB='#8a93a3'
DEFS=f'''<defs>
<pattern id="hn" patternUnits="userSpaceOnUse" width="5" height="5" patternTransform="rotate(45)"><rect width="5" height="5" fill="#d3d9e2"/><line x1="0" y1="0" x2="0" y2="5" stroke="{NAVY}" stroke-width="1.4"/></pattern>
<pattern id="hm" patternUnits="userSpaceOnUse" width="5" height="5" patternTransform="rotate(45)"><rect width="5" height="5" fill="#f9d4e3"/><line x1="0" y1="0" x2="0" y2="5" stroke="{MAG}" stroke-width="1.4"/></pattern>
<pattern id="hg" patternUnits="userSpaceOnUse" width="5" height="5" patternTransform="rotate(45)"><rect width="5" height="5" fill="#f1e7cc"/><line x1="0" y1="0" x2="0" y2="5" stroke="{GOLD}" stroke-width="1.4"/></pattern>
<pattern id="hl" patternUnits="userSpaceOnUse" width="5" height="5" patternTransform="rotate(45)"><rect width="5" height="5" fill="#eceff4"/><line x1="0" y1="0" x2="0" y2="5" stroke="#9aa6b8" stroke-width="1.2"/></pattern>
<marker id="ar" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{SUB}"/></marker>
<marker id="arm" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{MAG}"/></marker>
</defs>'''
FILL={'n':'url(#hn)','m':'url(#hm)','g':'url(#hg)','l':'url(#hl)'}
STROKE={'n':NAVY,'m':MAG,'g':GOLD,'l':'#9aa6b8'}

def svg(w,h,body): return f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="IBM Plex Sans KR, sans-serif">{DEFS}{body}</svg>'
def t(x,y,s,size=10,fill=TXT,anchor='start',weight=400,extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {extra}>{s}</text>'

def hbar(items, w=520, h=250, vmax=None, step=None, unit='', fmt=str, label_w=130, note=''):
    """items: (label, value, style, tag)"""
    vmax = vmax or max(v for _,v,_,_ in items)*1.15
    x0, x1, y0 = label_w, w-60, 22
    bh = (h-y0-30)/len(items)
    b=''
    if step:
        v=0
        while v<=vmax+1e-9:
            x=x0+(x1-x0)*v/vmax
            b+=f'<line x1="{x}" y1="{y0-6}" x2="{x}" y2="{h-24}" stroke="{GRID}"/>'+t(x,h-10,fmt(v),9,SUB,'middle')
            v+=step
    if unit: b+=t(x1+50,h-10,unit,8.5,SUB,'end')
    for i,(lab,val,st,tag) in enumerate(items):
        y=y0+i*bh+bh*0.18; bw=(x1-x0)*val/vmax; hh=bh*0.62
        b+=t(x0-10,y+hh/2+4,lab,10.5,TXT if st!='m' else MAG,'end',600 if st=='m' else 400)
        b+=f'<rect x="{x0}" y="{y}" width="{bw}" height="{hh}" fill="{FILL[st]}" stroke="{STROKE[st]}" stroke-width="1"/>'
        b+=t(x0+bw+6,y+hh/2+4,tag,10,MAG if st=='m' else TXT,'start',700 if st=='m' else 600)
    b+=f'<line x1="{x0}" y1="{y0-8}" x2="{x0}" y2="{h-24}" stroke="{TXT}" stroke-width="1"/>'
    return svg(w,h,b)

def vbar(cats, series, w=520, h=260, vmax=100, step=20, unit='', fmt=str, toplabels=None, line=None, line_max=None, line_unit=''):
    """series: list of (name, values, style). toplabels: list per category list of strings per series"""
    x0,x1,y0,y1=48,w-(48 if line else 14),22,h-32
    b=t(x0-40,y0-10,unit,8.5,SUB)
    v=0
    while v<=vmax+1e-9:
        y=y1-(y1-y0)*v/vmax
        b+=f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{GRID}"/>'+t(x0-6,y+3,fmt(v),9,SUB,'end'); v+=step
    gw=(x1-x0)/len(cats); ns=len(series); bw=min(46,gw*0.62/ns)
    for ci,c in enumerate(cats):
        cx=x0+gw*ci+gw/2
        b+=t(cx,y1+15,c,10.5,TXT,'middle')
        for si,(nm,vals,st) in enumerate(series):
            val=vals[ci]; st2=st[ci] if isinstance(st,list) else st
            bx=cx-bw*ns/2+si*bw; bh=(y1-y0)*val/vmax
            b+=f'<rect x="{bx+1}" y="{y1-bh}" width="{bw-2}" height="{bh}" fill="{FILL[st2]}" stroke="{STROKE[st2]}" stroke-width="1"/>'
            if toplabels: b+=t(bx+bw/2,y1-bh-6,toplabels[ci][si],10,MAG if st2=='m' else TXT,'middle',700)
    if line:
        vals,lmax,lstep=line
        pts=[(x0+gw*i+gw/2, y1-(y1-y0)*vv/lmax) for i,vv in enumerate(vals)]
        b+=f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{GOLD}" stroke-width="1.6" stroke-dasharray="5 3"/>'
        for (x,y),vv in zip(pts,vals):
            b+=f'<circle cx="{x}" cy="{y}" r="3.5" fill="#fff" stroke="{GOLD}" stroke-width="1.6"/>'+f'<rect x="{x+28}" y="{y-20}" width="62" height="15" fill="#fff" stroke="{GOLD}" stroke-width="0.6"/>'+t(x+59,y-9,f'{vv:,}세트',9.5,GOLD,'middle',700)
        vv=0
        while vv<=lmax+1e-9:
            y=y1-(y1-y0)*vv/lmax; b+=t(x1+6,y+3,f'{vv:,}',9,GOLD); vv+=lstep
        b+=t(x1+44,y0-10,line_unit,8.5,GOLD,'end')
    b+=f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{TXT}"/>'
    return svg(w,h,b)

def legend(items):
    sw={'n':'#2b3448','m':'#d6246e','g':'#b8952f','l':'#9aa6b8'}
    return '<div class="legend">'+''.join(f'<span><i style="background:{sw[s]}"></i>{n}</span>' for n,s in items)+'</div>'
