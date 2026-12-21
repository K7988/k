import sys,re
K=sys.argv[3]; B=K=='05'
if B: sys.argv[3]='03'
P={
'01':dict(m='#592F88',m2='#e3d6ef',m3='#f0e8f7',n='#2e2a36',g='#8fb31a',gt='#f1f9d6',gt2='#f4fadf',l='#ADFF2F',l2='#d6f59a',
          th='#8246AF',r1='#f7f2fb',r2='#ebdff4',k='#592F88',bg='#F8F8EF',bg2='#fbfbf4',acc='#C7EA46'),
'02':dict(m='#7d5e8e',m2='#e8dcef',m3='#f3ecf7',n='#4a4458',g='#86a35f',gt='#eef5e2',gt2='#f3f8ea',l='#D5EF9A',l2='#e6f3c6',
          th='#9475A5',r1='#fdfaf2',r2='#f1e8f6',k='#6a4c7a',bg='#FFF9ED',bg2='#fffcf4',acc='#C7A9DD'),
'03':dict(m='#4E0F96',m2='#dcc8f0',m3='#efe4fa',n='#2e2a36',g='#5E9E12',gt='#e9fbc4',gt2='#f1fdd6',l='#ADFF2F',l2='#d2f78f',
          th='#ADFF2F',r1='#f8ffe9',r2='#e9fcc4',k='#3c6b06',bg='#f6fce6',bg2='#fafdf0',acc='#ADFF2F'),
'04':dict(m='#8B3A12',m2='#ecd2bf',m3='#f6e9dd',n='#3B2A20',g='#B07D4F',gt='#f3e6d3',gt2='#f8efe2',l='#D9BF9A',l2='#e8d8bf',
          th='#6B4226',r1='#fbf7f1',r2='#f1e6d6',k='#5a3418',bg='#F7F1E8',bg2='#fbf8f3',acc='#C09060'),
}[sys.argv[3]]
M={'#d6246e':P['m'],'#f9d4e3':P['m2'],'#fbe9f1':P['m3'],'#2b3448':P['n'],'#b8952f':P['g'],
   '#f1e7cc':P['gt'],'#f6efdc':P['gt2'],'#9aa6b8':P['l'],'#c9ced8':P['l2'],
   '#2f5f9e':P['th'],'#eaf2fb':P['r1'],'#d6e5f6':P['r2'],'#1d3f6e':P['k'],'#eef1f6':P['bg'],
   '#f3f4f7':P['bg'],'#f5f5f8':P['bg'],'#f6f7fa':P['bg2'],'#fafbfc':P['bg2']}
s=open(sys.argv[1]).read()
s=re.sub(r'#[0-9a-fA-F]{6}\b',lambda m:M.get(m.group(0).lower(),m.group(0)),s)
a=P['acc']
s=s.replace('</style>',f'''.ct:before{{background:{a}!important}}.bar{{border-top:2pt solid {a}!important}}
.tile{{border-top:1.6pt solid {a}!important}}.box{{border-left:1.6pt solid {a}!important}}.mean{{border-top:1.6pt solid {a}!important}}</style>''',1)
if sys.argv[3]=='03':
    s=s.replace('</style>','''th{color:#1e2330!important;font-weight:700!important;border-right-color:#f8ffe9!important}
.hi{color:#4E0F96!important;font-weight:800!important;background:linear-gradient(transparent 58%,#d9ff8f 58%)}
.dc{color:#4E0F96!important}.tile .v{color:#4E0F96!important}.num{color:#4E0F96!important}
.bar{border-top:3pt solid #ADFF2F!important}.tile{border-top:3pt solid #ADFF2F!important}
.box{border-left:3pt solid #ADFF2F!important}.mean{border-top:3pt solid #ADFF2F!important;background:#f6fce6!important}
.mean h4,.kick,.tgh em,.tr b{color:#4E0F96!important}.ct:before{background:#7fd11b!important}
.rule{border-top-color:#7fd11b!important}</style>''',1)
if B:
    s=re.sub('#e3e6ec','#e6d6c2',s,flags=re.I)
    s=s.replace('</style>','''.rule{border-top:1.4pt solid #8B5A2B!important}.bar,.tile{border-top:3pt solid #8B5A2B!important}
.box{border-left:3pt solid #8B5A2B!important}.mean{border-top:3pt solid #8B5A2B!important}
.msg{border-left:1.6pt solid #8B5A2B!important}.tgh{border-bottom:1.2pt solid #8B5A2B!important}.tr{border-bottom-color:#e6d6c2!important}
td{border-bottom:0.5pt solid #d9bf9a}table{border-bottom:1.2pt solid #8B5A2B}.disc{border-top-color:#8B5A2B!important}</style>''',1)
    open(sys.argv[2],'w').write(s)
if sys.argv[3]=='04':
    s=s.replace('</style>','''.hi{color:#8B3A12!important;font-weight:800!important;background:linear-gradient(transparent 58%,#f1dcc0 58%)}
.dc,.tile .v,.num,.mean h4,.kick,.tgh em,.tr b{color:#8B3A12!important}
.bar,.tile{border-top:3pt solid #C09060!important}.box{border-left:3pt solid #C09060!important}
.mean{border-top:3pt solid #C09060!important}.ct:before{background:#B07D4F!important}.rule{border-top-color:#B07D4F!important}</style>''',1)
open(sys.argv[2],'w').write(s)
