"""HTML 파일을 비밀번호로 암호화해 잠금 화면이 붙은 HTML로 만든다.
사용: python3 tools/lock_html.py 원본.html 출력.html  (비밀번호는 환경변수 LOCK_PW)
AES-256-GCM, 키는 PBKDF2-SHA256(600,000회)로 유도. 브라우저 WebCrypto로 복호화."""
import os, sys, base64, json
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
src, dst = sys.argv[1], sys.argv[2]
pw = os.environ["LOCK_PW"].encode()
ITER = 600000
salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw)
ct = AESGCM(key).encrypt(iv, open(src, 'rb').read(), None)
b = lambda x: base64.b64encode(x).decode()
title = "1기 공공기관 지방이전 현황 보고"
P = json.dumps({"s": b(salt), "i": b(iv), "n": ITER, "c": b(ct)})
html = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>
body{{margin:0;height:100vh;display:flex;align-items:center;justify-content:center;background:#0f2a4a;font-family:"Pretendard","Malgun Gothic","Apple SD Gothic Neo",sans-serif}}
.box{{background:#fff;border-radius:12px;padding:32px 36px;width:320px;box-shadow:0 10px 40px rgba(0,0,0,.35);text-align:center}}
h1{{font-size:18px;color:#0f2a4a;margin:0 0 6px}}p{{font-size:13px;color:#6b7280;margin:0 0 20px}}
input{{width:100%;box-sizing:border-box;font-size:22px;letter-spacing:8px;text-align:center;padding:10px;border:1px solid #d1d5db;border-radius:8px;outline:none}}
input:focus{{border-color:#1d4fa8}}
button{{margin-top:14px;width:100%;padding:11px;font-size:15px;font-weight:600;color:#fff;background:#0f2a4a;border:0;border-radius:8px;cursor:pointer}}
button:disabled{{opacity:.6;cursor:wait}}#msg{{min-height:18px;margin-top:10px;font-size:13px;color:#c4122f}}
</style></head><body>
<form class="box" id="f" autocomplete="off">
<h1>{title}</h1><p>접근이 제한된 자료입니다. 비밀번호를 입력하세요.</p>
<input id="pw" type="password" inputmode="numeric" autofocus aria-label="비밀번호">
<button id="go" type="submit">열기</button><div id="msg"></div>
</form>
<script>
const P={P};
const d=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
document.getElementById('f').onsubmit=async e=>{{
  e.preventDefault();const btn=document.getElementById('go'),msg=document.getElementById('msg');
  btn.disabled=true;msg.style.color='#6b7280';msg.textContent='확인 중…';
  try{{
    const base=await crypto.subtle.importKey('raw',new TextEncoder().encode(document.getElementById('pw').value),'PBKDF2',false,['deriveKey']);
    const key=await crypto.subtle.deriveKey({{name:'PBKDF2',salt:d(P.s),iterations:P.n,hash:'SHA-256'}},base,{{name:'AES-GCM',length:256}},false,['decrypt']);
    const html=new TextDecoder().decode(await crypto.subtle.decrypt({{name:'AES-GCM',iv:d(P.i)}},key,d(P.c)));
    document.open();document.write(html);document.close();
  }}catch(err){{msg.style.color='#c4122f';msg.textContent=window.crypto&&crypto.subtle?'비밀번호가 올바르지 않습니다.':'이 브라우저에서는 열 수 없습니다(파일을 크롬·엣지로 여세요).';btn.disabled=false;document.getElementById('pw').select();}}
}};
</script></body></html>"""
open(dst, 'w', encoding='utf-8').write(html)
print('locked', dst, len(html))
