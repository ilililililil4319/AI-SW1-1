#!/usr/bin/env bash
# 04_js_basics.sh — 요구사항 4. JavaScript 기초 (defer, const/let, addEventListener, DOM 조작)
source "$(dirname "$0")/lib.sh"
need_venv
start_log 04_js_basics "4. JavaScript 기초 (DOM, 이벤트)"

section "defer로 연결한 JS 파일 (순서대로 실행)"
run grep -n '<script' index.html

section "var, onclick 이 없는지 (0줄이어야 정상)"
try grep -n -E '\bvar |onclick' index.html js/*.js

section "이벤트 연결 (addEventListener)"
run grep -n 'addEventListener' js/*.js

section "자동 검사 (파일)"
run python3 tests/static_check.py js

section "계산 함수 단위 테스트 (utils.js)"
run "$PY" tests/e2e.py unit
finish
