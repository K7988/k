"""Fetch specific Commons files: fetch_files.py OUTDIR ID=File:Name.jpg ..."""
import html, json, re, sys, time, urllib.parse, urllib.request, pathlib
UA = "DataBriefingBuilder/1.0 (https://www.mediawiki.org/wiki/API:Etiquette) curl/8"
OUT = pathlib.Path(sys.argv[1]); mp = OUT / "candidates_cat_ws.json"
meta = json.loads(mp.read_text()) if mp.exists() else {}
OKLIC = re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? [0-9.]+)", re.I)
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=60).read()
txt = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
for arg in sys.argv[2:]:
    iid, fname = arg.split("=", 1)
    fname = fname.replace(" ", "_")
    try:
        p = html.unescape(get("https://commons.wikimedia.org/wiki/" + urllib.parse.quote(fname)).decode())
    except Exception as e:
        print(iid, "page-fail", e); continue
    lic = re.search(r'class="licensetpl_short"[^>]*>(.*?)</span>', p, re.S); lic = txt(lic.group(1)) if lic else ""
    aut = re.search(r'id="fileinfotpl_aut"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>', p, re.S); aut = txt(aut.group(1)).split("\n")[0][:60] if aut else ""
    o = re.search(r'https://upload\.wikimedia\.org/wikipedia/commons/([0-9a-f])/([0-9a-f]{2})/([^"\s?#]+?\.(?:jpe?g|JPE?G))[?"]', p)
    if not o or not OKLIC.match(lic):
        print(iid, "skip", lic); continue
    a, b, n = o.groups()
    th = f"https://upload.wikimedia.org/wikipedia/commons/thumb/{a}/{b}/{n}/960px-{n}"
    fn = OUT / f"{iid}_w0.jpg"
    try: fn.write_bytes(get(th))
    except Exception: fn.write_bytes(get(f"https://upload.wikimedia.org/wikipedia/commons/thumb/{a}/{b}/{n}/500px-{n}"))
    meta[iid] = [{"file": fn.name, "title": urllib.parse.unquote(fname), "artist": aut, "license": lic,
                  "page": "https://commons.wikimedia.org/wiki/" + fname, "source": "Wikimedia Commons"}]
    mp.write_text(json.dumps(meta, ensure_ascii=False, indent=1)); print(iid, "ok", lic, aut); time.sleep(1)
