# -*- coding: utf-8 -*-
"""Openverse(api.openverse.org)에서 아이디어별 CC 사진 후보 3장을 받는다."""
import json, sys, time, urllib.parse, urllib.request, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ideas import IDEAS
UA = "DataBriefingBuilder/1.0"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
only = set(sys.argv[2:])
mp = OUT / "candidates.json"
meta = json.loads(mp.read_text()) if mp.exists() else {}

def get(url):
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                return r.read()
        except Exception as ex:
            err = ex; time.sleep(6 * (i + 1))
    raise err

for use, items in IDEAS.items():
    for iid, kw, title, desc, q in items:
        if (only and iid not in only) or (not only and meta.get(iid)):
            continue
        d = json.loads(get("https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(
            {"q": q, "page_size": 8, "license_type": "commercial,modification", "aspect_ratio": "wide", "mature": "false"})))
        cands = []
        for r in d.get("results", []):
            if (r.get("width") or 0) < 640:
                continue
            fn = OUT / f"{iid}_{len(cands)}.jpg"
            try:
                fn.write_bytes(get(f"https://api.openverse.org/v1/images/{r['id']}/thumb/"))
            except Exception:
                continue
            cands.append({"file": fn.name, "title": r["title"], "artist": r.get("creator") or "",
                          "license": f"CC {r['license'].upper()} {r.get('license_version') or ''}".replace("CC CC0", "CC0").replace("CC PDM", "Public Domain").strip(),
                          "page": r.get("foreign_landing_url"), "source": r.get("source")})
            time.sleep(1.5)
            if len(cands) == 3:
                break
        meta[iid] = cands
        mp.write_text(json.dumps(meta, ensure_ascii=False, indent=1))
        print(iid, q, len(cands), flush=True)
        time.sleep(2)
