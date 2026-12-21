import sys,re
INK='#1B2A2F'; FOREST='#17704F'; FT1='#DCEDE4'; FT2='#EEF6F1'; PLUM='#6A2563'; SAND='#A88555'; PAPER='#F1F2F2'; FOG='#E3E6E6'; GRAY='#7F8A88'; LG='#CDD3D1'; HAIR='#DAD9D2'
M={'#d6246e':FOREST,'#f9d4e3':FT1,'#fbe9f1':FT2,'#2b3448':GRAY,'#b8952f':'#B4BCBB','#f1e7cc':'#F1F2F2','#f6efdc':'#F1F2F2',
   '#9aa6b8':LG,'#c9ced8':LG,'#a11d2f':PLUM,'#fbe9f2':'#F1E4EF','#1e2330':INK,'#3a4150':'#3A4648','#e3e6ec':HAIR,
   '#eaf2fb':'#ffffff','#d6e5f6':'#ffffff','#2f5f9e':'transparent','#1d3f6e':INK,'#eef1f6':'#EEF1EF',
   '#f3f4f7':PAPER,'#f5f5f8':PAPER,'#f6f7fa':'#F6F7F7','#fafbfc':'#F8F9F9','#9aa1ad':'#A3ABA9','#8a93a3':'#8A9391'}
SOLID={'url(#hn)':'#7F8A88','url(#hm)':FOREST,'url(#hg)':'#B4BCBB','url(#hl)':'#CDD3D2'}
s=open(sys.argv[1]).read()
for k,v in SOLID.items(): s=s.replace(k,v)
s=re.sub(r'#[0-9a-fA-F]{6}\b',lambda m:M.get(m.group(0).lower(),m.group(0)),s)
css=f'''th{{background:transparent!important;color:{INK}!important;font-weight:700!important;border-top:1.4pt solid {INK};border-bottom:0.8pt solid {INK};border-right:none!important;text-align:left!important}}
td{{background:#fff!important;border-right:none!important;border-bottom:0.4pt solid {HAIR}!important}}
td.k{{color:{INK}!important;font-weight:700}}
.hi{{color:{PLUM}!important;font-weight:800!important}}
.dc,.tile .v,.kick,.tgh em,.tr b,.mean h4{{color:{FOREST}!important}}
.num{{color:{INK}!important}}.msg{{border-left:2pt solid {FOREST}!important;color:{INK}!important}}
.ct:before{{background:{FOREST}!important}}.rule{{border-top:0.8pt solid {INK}!important}}
.bar{{border-top:2.4pt solid {FOREST}!important}}.tile{{border-top:1.4pt solid {INK}!important}}
.box{{background:{PAPER}!important;border-left:2pt solid {FOREST}!important}}.box div.it2:before{{color:{FOREST}!important}}
.mean{{background:{FOG}!important;border-top:2pt solid {FOREST}!important}}
.note{{font-size:6.8pt!important;color:#5E6866!important}}.ft{{color:#7F8A88!important;font-size:6.2pt!important}}
.disc p{{color:#4E5856!important}}
.tgh{{border-bottom:1pt solid {INK}!important}}</style>'''
s=s.replace('</style>',css,1)
open(sys.argv[2],'w').write(s)
