#!/usr/bin/env bash
# 02_html.sh — 요구사항 2. HTML 구조 (시맨틱 태그, 섹션 6개, 앵커, alt, label)
source "$(dirname "$0")/lib.sh"
start_log 02_html "2. HTML 구조 (시맨틱 마크업)"

section "큰 뼈대 태그 (줄 번호)"
run grep -n -E '<(header|nav|main|section|article|footer)[ >]' index.html

section "네비게이션 앵커 링크"
run grep -n 'nav__link' index.html

section "이미지 alt, 폼 label for ↔ input id"
run grep -n -E '<img|<label|<input|<textarea' index.html

section "자동 검사"
run python3 tests/static_check.py html
finish
