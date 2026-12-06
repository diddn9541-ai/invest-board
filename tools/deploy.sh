#!/usr/bin/env bash
# 누적형 투자 게시판 PWA 배포 (GitHub Pages, public repo)
# 사용: bash tools/deploy.sh "커밋 메시지"
# - 공개 파일(index.html, app.js, styles.css, sw.js, manifest.json, data.json, icons/)만 gh-pages 브랜치로 올립니다.
# - tools/ (원본 캔버스 소스 포함, 민감정보 있음)는 절대 올라가지 않습니다.
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="diddn9541/invest-board"
export TZ=Asia/Seoul
MSG="${1:-게시판 업데이트 $(date '+%Y-%m-%d %H:%M KST')}"

# 게시판 제목 아래 '마지막 업데이트'에 쓸 시각을 meta.updated 에 기록 (KST, YYYY-MM-DDTHH:MM)
# sw.js 캐시 버전과 같은 시각을 씁니다(분이 바뀌어도 어긋나지 않게 date 는 한 번만).
NOW="$(date '+%Y-%m-%dT%H:%M')"
NEWV="v${NOW//[-T:]/}"
python3 - "$NOW" <<'PY'
import pathlib, sys
p = pathlib.Path("data.json")
raw = p.read_text(encoding="utf-8")
key = '"updated": "'
i = raw.find(key)
if i < 0:
    raise SystemExit("data.json meta.updated 를 찾지 못했습니다")
j = raw.find('"', i + len(key))
if j < 0:
    raise SystemExit("data.json meta.updated 닫는 따옴표가 없습니다")
p.write_text(raw[: i + len(key)] + sys.argv[1] + raw[j:], encoding="utf-8")
print("meta.updated =", sys.argv[1])
PY

# sw.js 캐시 버전을 바꿔서 앱 껍데기 갱신을 강제
sed -i -E "s/const VERSION = \"[^\"]+\";/const VERSION = \"${NEWV}\";/" sw.js

# 회장님이 지적하신 실수가 다시 올라가지 않게, 검사에 걸리면 배포를 멈춥니다.
# (민감정보 검사는 check.py 안에 기존 check_sensitive.py 규칙을 확장해 넣었습니다.)
CHECK_EXPECT_UPDATED="$NOW" python3 tools/check.py

STAGE="$(mktemp -d)"
cp index.html app.js styles.css sw.js manifest.json data.json "$STAGE/"
cp -r icons "$STAGE/"
touch "$STAGE/.nojekyll"

cd "$STAGE"
git init -q -b gh-pages
git config user.name "diddn9541"
git config user.email "344663153+diddn9541@users.noreply.github.com"
git add -A
if git ls-remote --exit-code --heads "https://github.com/${REPO}.git" gh-pages >/dev/null 2>&1; then
  git fetch -q "https://github.com/${REPO}.git" gh-pages
  git commit -q -m "$MSG"
  # 이전 기록 위에 새 커밋으로 쌓기
  TREE=$(git rev-parse 'HEAD^{tree}')
  NEW=$(git commit-tree "$TREE" -p FETCH_HEAD -m "$MSG")
  git push -q "https://github.com/${REPO}.git" "$NEW:refs/heads/gh-pages"
else
  git commit -q -m "$MSG"
  git push -q "https://github.com/${REPO}.git" gh-pages
fi
rm -rf "$STAGE"
echo "배포 요청 완료: https://diddn9541.github.io/invest-board/"
