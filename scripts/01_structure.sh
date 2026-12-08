#!/usr/bin/env bash
# 01_structure.sh — 요구사항 1. 프로젝트 기본 구성 (폴더 역할 분리, 파일 연결, 로컬 서버)
source "$(dirname "$0")/lib.sh"
start_log 01_structure "1. 프로젝트 기본 구성"

section "폴더 구조 (index.html, css/, js/, images/)"
run bash -c "find index.html css js images -type f | sort"

section "HTML이 CSS, JS를 어떻게 부르는지"
run grep -n -E '<link rel="stylesheet"|<script ' index.html

section "파일 내용 검사"
run python3 tests/static_check.py structure

section "로컬 서버로 열어 보기 (Live Server와 같은 역할을 python으로)"
note "VS Code Live Server 화면은 직접 캡처(📸 live-server.png). 여기서는 같은 일을 python3 -m http.server 로 확인한다."
python3 -m http.server 5599 --bind 127.0.0.1 >/dev/null 2>&1 &
SERVER_PID=$!
sleep 1
for path in "" css/style.css js/store.js images/profile.svg; do
  run curl -s -o /dev/null -w "%{http_code} %{content_type}  /$path\n" "http://127.0.0.1:5599/$path"
done
check "index.html 200" "curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:5599/ | grep -q 200"
check "css/style.css 200" "curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:5599/css/style.css | grep -q 200"
kill "$SERVER_PID" 2>/dev/null
finish
