#!/usr/bin/env bash
# 05_interaction.sh — 요구사항 5. 인터랙션 a~f (햄버거, 부드러운 스크롤, 탑 버튼, 네비, 다크 모드, 애니메이션)
source "$(dirname "$0")/lib.sh"
need_venv
start_log 05_interaction "5. 인터랙션 구현"

section "기준값 (js/config.js)"
run grep -n -E 'THRESHOLD' js/config.js

section "브라우저에서 클릭, 스크롤하며 확인"
run "$PY" tests/e2e.py interaction
finish
