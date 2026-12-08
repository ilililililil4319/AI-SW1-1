#!/usr/bin/env bash
# 09_state.sh — 요구사항 9. 상태 관리 패턴 (이벤트 → 상태 변경 → 화면 업데이트)
source "$(dirname "$0")/lib.sh"
need_venv
start_log 09_state "9. 상태 관리 패턴"

section "상태 저장소 (js/store.js): 상태 목록"
run grep -n -A9 '^const store = createStore' js/store.js

section "상태가 바뀌면 다시 그리는 곳 (subscribe)"
run grep -n 'store.subscribe' js/*.js

section "사용자 행동 → [state] 로그 → 화면 (?debug=1)"
run "$PY" tests/e2e.py state
finish
