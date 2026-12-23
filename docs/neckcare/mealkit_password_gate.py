import sys,os,re,base64,json
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
src,dst,pw=sys.argv[1],sys.argv[2],sys.argv[3]
html=open(src).read()
a=html.index('<section id="s4">'); t=html[a:html.index('</section>',a)]
logo=re.findall(r'<svg.*?</svg>',t,flags=re.S)[1].replace('<rect width="280" height="170" fill="#fff"/>','').replace('width="100%"','width="100%" role="img" aria-label="C FIVE 씨파이브 로고"')
salt=os.urandom(16); iv=os.urandom(12); it=250000
key=PBKDF2HMAC(hashes.SHA256(),32,salt,it).derive(pw.encode())
ct=AESGCM(key).encrypt(iv,html.encode(),None)
b=lambda x:base64.b64encode(x).decode()
title=re.search(r'<title>(.*?)</title>',html).group(1)
page=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;900&family=IBM+Plex+Sans+KR:wght@400;600&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}html,body{{margin:0;height:100%}}
body{{background:#1B2A2F;font-family:"IBM Plex Sans KR","Noto Sans KR",sans-serif;color:#1B2A2F;display:flex;align-items:center;justify-content:center;min-height:100vh}}
.wrap{{width:min(420px,92vw)}}
.card{{background:#FAF8F5;border-top:6px solid #D6246E;padding:34px 34px 28px;box-shadow:0 18px 48px rgba(0,0,0,.35)}}
.logo{{width:100%;max-width:330px;display:block;margin:0 auto 10px}}
.sub{{text-align:center;font-size:12.5px;color:#5E6866;margin:0 0 22px;letter-spacing:.2px}}
label{{display:block;font-size:12px;font-weight:600;color:#1B2A2F;margin-bottom:6px}}
.row{{display:flex;gap:8px}}
input{{flex:1;min-width:0;font:inherit;font-size:15px;padding:12px 14px;border:1.5px solid #CDD3D2;background:#fff;outline:none;border-radius:0}}
input:focus{{border-color:#D6246E}}
button{{flex:0 0 auto;white-space:nowrap;font:inherit;font-weight:700;font-size:14px;padding:0 22px;border:0;background:#D6246E;color:#fff;cursor:pointer}}
button:hover{{background:#B81D5D}}button:disabled{{background:#7F8A88;cursor:wait}}
.msg{{min-height:20px;font-size:12.5px;margin-top:10px;color:#D6246E;font-weight:600}}
.steps{{display:flex;justify-content:space-between;margin-top:22px;padding-top:16px;border-top:1px solid #E3E6E6;font-size:10.5px;color:#7F8A88}}
.steps b{{color:#D6246E;margin-right:2px}}
.foot{{text-align:center;color:#7F8A88;font-size:11px;margin-top:14px}}
.shake{{animation:sh .35s}}@keyframes sh{{20%,60%{{transform:translateX(-6px)}}40%,80%{{transform:translateX(6px)}}}}
</style></head><body>
<div class="wrap"><div class="card" id="card">
{logo.replace('<svg','<svg class="logo"',1)}
<p class="sub">밀키트 술집 사업기획서 · 비공개 자료</p>
<form id="f" autocomplete="off"><label for="pw">비밀번호</label>
<div class="row"><input id="pw" type="password" placeholder="비밀번호를 입력하세요" autofocus><button id="go" type="submit">입장</button></div>
<div class="msg" id="m" role="alert"></div></form>
<div class="steps"><span><b>C1</b>고르고</span><span><b>C2</b>요리하고</span><span><b>C3</b>찍고</span><span><b>C4</b>마시고</span><span><b>C5</b>가져가고</span></div>
</div><div class="foot">허가된 분만 열람할 수 있습니다.</div></div>
<script>
const D={json.dumps({'s':b(salt),'i':b(iv),'n':it,'c':b(ct)})};
const u=x=>Uint8Array.from(atob(x),c=>c.charCodeAt(0));
async function open_(pw){{
  const base=await crypto.subtle.importKey('raw',new TextEncoder().encode(pw),'PBKDF2',false,['deriveKey']);
  const key=await crypto.subtle.deriveKey({{name:'PBKDF2',salt:u(D.s),iterations:D.n,hash:'SHA-256'}},base,{{name:'AES-GCM',length:256}},false,['decrypt']);
  const pt=await crypto.subtle.decrypt({{name:'AES-GCM',iv:u(D.i)}},key,u(D.c));
  return new TextDecoder().decode(pt);
}}
document.getElementById('f').addEventListener('submit',async e=>{{
  e.preventDefault();const pw=document.getElementById('pw'),m=document.getElementById('m'),go=document.getElementById('go'),card=document.getElementById('card');
  if(!pw.value){{m.textContent='비밀번호를 입력하세요.';return}}
  go.disabled=true;m.textContent='';
  try{{const h=await open_(pw.value);document.open();document.write(h);document.close();}}
  catch(err){{go.disabled=false;m.textContent='비밀번호가 맞지 않습니다.';card.classList.remove('shake');void card.offsetWidth;card.classList.add('shake');pw.select();}}
}});
</script></body></html>'''
open(dst,'w').write(page); print(len(page))
