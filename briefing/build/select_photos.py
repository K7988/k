# -*- coding: utf-8 -*-
"""후보 중 고른 사진을 photos/에 복사하고 selected.json을 갱신한다.  사용: select_photos.py CAND_DIR R1=o0 C3=c1 ..."""
import json, shutil, sys, pathlib
cand = pathlib.Path(sys.argv[1]); here = pathlib.Path(__file__).parent / "photos"; here.mkdir(exist_ok=True)
src = {"o": json.loads((cand / "candidates.json").read_text()) if (cand / "candidates.json").exists() else {},
       "c": {}}
for f in sorted(cand.glob("candidates_cat_*.json")):
    src["c"].update({k: v for k, v in json.loads(f.read_text()).items() if v})
selp = here / "selected.json"
sel = json.loads(selp.read_text()) if selp.exists() else {}
for arg in sys.argv[2:]:
    iid, pick = arg.split("=")
    if pick == "-":
        sel.pop(iid, None); continue
    c = src[pick[0]][iid][int(pick[1:])]
    dst = f"{iid}.jpg"
    shutil.copy(cand / c["file"], here / dst)
    sel[iid] = dict(c, file=dst)
selp.write_text(json.dumps(sel, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(sel), "selected")
