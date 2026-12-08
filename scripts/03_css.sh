#!/usr/bin/env bash
# 03_css.sh — 요구사항 3. CSS (변수, 다크 모드 변수, Flex, Grid, 반응형, hover)
source "$(dirname "$0")/lib.sh"
need_venv
start_log 03_css "3. CSS 스타일링 (레이아웃, 반응형)"

section "CSS 변수와 다크 모드 변수"
run grep -n -E '^:root|^\[data-theme="dark"\]|--color-bg:|--font-base|--space-md:' css/style.css

section "레이아웃: 네비 Flexbox, Projects Grid"
run grep -n -A4 -E '^\.nav \{|^\.projects__grid \{' css/style.css

section "반응형 브레이크포인트 (모바일 퍼스트 = min-width)"
run grep -n '@media' css/style.css

section "자동 검사 (파일)"
run python3 tests/static_check.py css

section "실제 브라우저에서 화면 폭별 확인"
run "$PY" tests/e2e.py responsive
finish
