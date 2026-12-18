#!/usr/bin/env python3
"""완성된 뷰어 HTML(이미지가 base64로 들어 있는 단일 파일) → projects/<이름>/ (project.json + 이미지 파일).

원본 "공간별_대안_ONE-R_S.html" 형식과 tools/build.py 가 만든 형식 둘 다 읽습니다.
뽑아낸 뒤 project.json 을 고치고 build.py 로 다시 만들면 됩니다.

사용법:
    python3 tools/extract.py 공간별_대안_ONE-R_S.html projects/one-r-samseong
"""
import argparse
import base64
import json
import os
import re
import sys

EXT = {"image/jpeg": "jpg", "image/png": "png", "image/webp": "webp", "image/gif": "gif", "image/svg+xml": "svg"}
URI = re.compile(r"data:([\w/+.-]+);base64,([A-Za-z0-9+/=]+)")


def save(uri, folder, name, pdir):
    m = URI.fullmatch(uri)
    if not m:
        return uri  # 이미 경로
    rel = f"{folder}/{name}.{EXT.get(m.group(1), 'bin')}"
    os.makedirs(os.path.join(pdir, folder), exist_ok=True)
    with open(os.path.join(pdir, rel), "wb") as f:
        f.write(base64.b64decode(m.group(2)))
    return rel


def js_object(src, name):
    """`const NAME = {...};` 또는 `[...]` 리터럴을 잘라 냄 (괄호 짝 맞추기, 문자열 안은 무시)."""
    m = re.search(r"const\s+" + name + r"\s*=\s*", src)
    if not m:
        return None
    i = m.end()
    open_c = src[i]
    close_c = {"{": "}", "[": "]"}[open_c]
    depth, q, j = 0, None, i
    while j < len(src):
        c = src[j]
        if q:
            if c == "\\":
                j += 1
            elif c == q:
                q = None
        elif c in "\"'`":
            q = c
        elif c == open_c:
            depth += 1
        elif c == close_c:
            depth -= 1
            if depth == 0:
                return src[i:j + 1]
        j += 1
    raise ValueError(name + " 리터럴이 끝나지 않음")


def js_to_json(lit, consts):
    lit = re.sub(r"//[^\n]*", "", lit)                         # 줄 주석
    lit = re.sub(r"/\*.*?\*/", "", lit, flags=re.S)             # 블록 주석
    for k, v in consts.items():                                 # name:ALT 같은 상수
        lit = re.sub(r"(?<=[:\[,\s])" + k + r"(?=[\s,}\]])", json.dumps(v, ensure_ascii=False), lit)
    lit = re.sub(r"([{,]\s*)([A-Za-z_]\w*)\s*:", r'\1"\2":', lit)  # 따옴표 없는 키
    lit = re.sub(r",\s*([}\]])", r"\1", lit)                    # 끝 쉼표
    return json.loads(lit)


def pretty(obj):
    """사람이 고치기 쉬운 JSON: 숫자·짧은 객체 배열과 작은 객체는 한 줄로."""
    txt = json.dumps(obj, ensure_ascii=False, indent=2)
    flat = lambda m: re.sub(r"\s*\n\s*", " ", m.group(0)).replace("[ ", "[").replace(" ]", "]").replace("{ ", "{").replace(" }", "}")
    txt = re.sub(r"\{[^{}\[\]]*\}", lambda m: flat(m) if len(flat(m)) < 120 else m.group(0), txt)
    txt = re.sub(r"\[[^\[\]{]*(\{[^{}\n]*\}[^\[\]{]*)*\]", lambda m: flat(m) if len(flat(m)) < 160 else m.group(0), txt)
    return txt


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html")
    ap.add_argument("project_dir")
    args = ap.parse_args()
    src = open(args.html, encoding="utf-8").read()
    pdir = os.path.abspath(args.project_dir)
    os.makedirs(pdir, exist_ok=True)

    built = js_object(src, "PROJECT")
    if built:  # build.py 형식
        proj = json.loads(built)
    else:      # 원본 형식
        consts = dict(re.findall(r'const\s+([A-Z_]+)\s*=\s*"([^"]*)"\s*;', src))
        proj = {
            "images": json.loads(js_object(src, "IMG")),
            "before": json.loads(js_object(src, "BEFORE") or "{}"),
            "spaces": js_to_json(js_object(src, "SPACES"), consts),
        }
        g = lambda pat: (re.search(pat, src, re.S) or [None, ""])[1].strip()
        proj["project"] = g(r'class="proj">(.*?)<')
        proj["title"] = g(r"<h1>(.*?)</h1>")
        proj["docTitle"] = g(r"<title>(.*?)</title>")
        proj["labels"] = {"before": g(r'it\.bl\s*\|\|\s*"([^"]*)"') or "BEFORE",
                          "after": g(r'class="lbl a">([^<$]*)<') or "AFTER"}
        logo = re.search(r'<div class="logo"><img src="([^"]+)" alt="([^"]*)"', src)
        if logo:
            proj["logo"] = {"src": logo.group(1), "alt": logo.group(2).replace("&amp;", "&")}

    proj["images"] = {k: save(v, "img", k, pdir) for k, v in proj["images"].items()}
    proj["before"] = {k: save(v, "before", k, pdir) for k, v in proj.get("before", {}).items()}
    if proj.get("logo"):
        proj["logo"]["src"] = save(proj["logo"]["src"], ".", "logo", pdir).lstrip("./")
    proj.setdefault("output", os.path.splitext(os.path.basename(args.html))[0])

    order = ["project", "title", "docTitle", "output", "labels", "logo", "spaces", "images", "before"]
    proj = {k: proj[k] for k in order if k in proj} | {k: v for k, v in proj.items() if k not in order}
    with open(os.path.join(pdir, "project.json"), "w", encoding="utf-8") as f:
        f.write(pretty(proj) + "\n")
    print(f"{pdir}/project.json  (공간 {len(proj['spaces'])}, AFTER {len(proj['images'])}, BEFORE {len(proj['before'])})")


if __name__ == "__main__":
    sys.exit(main())
