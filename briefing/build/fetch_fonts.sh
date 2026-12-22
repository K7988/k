#!/usr/bin/env bash
# 새 컨테이너에서 글꼴이 없을 때 build/fonts/ 를 채운다 (npm @fontsource 패키지, git 제외 폴더).
set -euo pipefail
cd "$(dirname "$0")"
[ -f fonts/sans/400.css ] && [ -f fonts/serif/400.css ] && [ -f fonts/inter/400.css ] && { echo "fonts ok"; exit 0; }
tmp=$(mktemp -d)
( cd "$tmp" && npm pack --silent @fontsource/noto-sans-kr @fontsource/noto-serif-kr @fontsource/inter >/dev/null )
mkdir -p fonts
for pair in "noto-sans-kr:sans" "noto-serif-kr:serif" "inter:inter"; do
  pkg=${pair%%:*}; dir=${pair##*:}
  rm -rf "fonts/$dir"; mkdir -p "fonts/$dir"
  tar -xzf "$tmp"/fontsource-"$pkg"-*.tgz -C "$tmp"
  cp "$tmp"/package/*.css "fonts/$dir/"; cp -r "$tmp"/package/files "fonts/$dir/"
  rm -rf "$tmp"/package
done
rm -rf "$tmp"; echo "fonts fetched"
