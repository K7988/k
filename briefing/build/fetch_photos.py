# -*- coding: utf-8 -*-
"""Wikimedia Commons에서 아이디어별 자유 라이선스 사진 후보를 받는다(후보 3장)."""
import json, re, sys, time, urllib.parse, urllib.request, pathlib, html
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ideas import IDEAS

UA = "DataBriefingBuilder/1.0 (https://www.mediawiki.org/wiki/API:Etiquette) curl/8"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
OK = re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? [0-9.]+)", re.I)
only = set(sys.argv[2:])


def get(url, tries=5):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read()
        except Exception as ex:  # 429 등은 백오프
            time.sleep(4 * (i + 1))
            err = ex
    raise err


def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


meta = {}
mp = OUT / "candidates.json"
if mp.exists():
    meta = json.loads(mp.read_text())
for use, items in IDEAS.items():
    for iid, kw, title, desc, q in items:
        if (only and iid not in only) or (iid in meta and not only):
            continue
        api = ("https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search"
               f"&gsrsearch={urllib.parse.quote(q + ' filetype:bitmap')}&gsrnamespace=6&gsrlimit=12"
               "&prop=imageinfo&iiprop=url|extmetadata|size|mime&iiurlwidth=800")
        d = json.loads(get(api))
        pages = sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
        cands = []
        for p in pages:
            ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
            lic = m.get("LicenseShortName", {}).get("value", "")
            if ii.get("mime") != "image/jpeg" or not OK.match(lic) or ii["width"] < 900 or ii["width"] < ii["height"]:
                continue
            fn = OUT / f"{iid}_{len(cands)}.jpg"
            fn.write_bytes(get(ii["thumburl"]))
            cands.append({"file": fn.name, "title": p["title"], "artist": strip(m.get("Artist", {}).get("value", ""))[:60],
                          "license": lic, "page": ii["descriptionurl"]})
            time.sleep(1)
            if len(cands) == 3:
                break
        meta[iid] = cands
        print(iid, q, len(cands), flush=True)
        mp.write_text(json.dumps(meta, ensure_ascii=False, indent=1))
        time.sleep(1.5)
