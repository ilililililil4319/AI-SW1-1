#!/usr/bin/env bash
# 10_deploy.sh — 요구사항 10. GitHub Pages 배포 주소에서 모든 기능 확인
source "$(dirname "$0")/lib.sh"
need_venv
PAGES_URL="${PAGES_URL:-https://ilililililil4319.github.io/AI-SW1-1/}"
start_log 10_deploy "10. 배포 (GitHub Pages)"

section "배포 주소 응답"
run curl -s -o /dev/null -w "HTTP %{http_code}  %{url_effective}\n" "$PAGES_URL"
run bash -c "curl -s '$PAGES_URL' | grep -o '<title>.*</title>'"
for path in css/style.css js/projects.js images/profile.svg; do
  run curl -s -o /dev/null -w "HTTP %{http_code}  /$path\n" "$PAGES_URL$path"
done

section "배포 주소에서 브라우저로 기능 확인 (진짜 GitHub API)"
run "$PY" tests/e2e.py deploy --url "$PAGES_URL"
finish
