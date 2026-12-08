#!/usr/bin/env bash
# 06_form.sh — 요구사항 6. 폼 UX (필수값, 이메일 형식, 에러 위치, preventDefault, 성공 메시지)
source "$(dirname "$0")/lib.sh"
need_venv
start_log 06_form "6. 폼 UX"

section "검사 규칙 (js/utils.js)"
run grep -n -A9 '^const validateContact' js/utils.js

section "브라우저에서 입력, 제출하며 확인"
run "$PY" tests/e2e.py form
finish
