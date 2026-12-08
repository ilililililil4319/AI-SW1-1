#!/usr/bin/env bash
# 13_screenshots.sh — 제출용 화면 자동 캡처 (데스크톱, 태블릿, 모바일, 다크 모드, 상태별)
source "$(dirname "$0")/lib.sh"
need_venv
start_log 13_screenshots "화면 자동 캡처"
run "$PY" tests/e2e.py screenshots
run bash -c "ls -1 docs/screenshots/auto/"
finish
