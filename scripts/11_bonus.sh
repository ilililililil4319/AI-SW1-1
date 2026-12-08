#!/usr/bin/env bash
# 11_bonus.sh — 보너스 1~4 (필터, 타이핑, 폼 실제 전송, 시스템 다크 모드)
source "$(dirname "$0")/lib.sh"
need_venv
start_log 11_bonus "보너스 과제"
run "$PY" tests/e2e.py bonus
finish
