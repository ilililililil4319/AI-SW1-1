#!/usr/bin/env bash
# 07_es6.sh — 요구사항 7. ES6+ 문법과 배열 메서드
source "$(dirname "$0")/lib.sh"
start_log 07_es6 "7. ES6+ 문법, 배열 메서드"

section "map: GitHub 데이터 → 카드 HTML"
run grep -n -E 'shown\.map\(toCard\)|data\.map\(pickRepo\)' js/*.js

section "filter: 포크 제외, 언어 필터"
run grep -n '\.filter(' js/*.js

section "forEach, 구조분해 할당, 템플릿 리터럴"
run grep -n -m3 '\.forEach(' js/form.js js/reveal.js
run grep -n -E '^const toCard|^  const toCard|const \{ status, items, error \}' js/projects.js
run grep -c '\${' js/projects.js

section "자동 검사"
run python3 tests/static_check.py es6
finish
