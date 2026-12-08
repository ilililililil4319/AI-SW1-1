#!/usr/bin/env bash
# 12_scale.sh — 대량 데이터 성능: 저장소 1천, 1만, 10만 개를 넣었을 때 렌더링 시간
source "$(dirname "$0")/lib.sh"
need_venv
start_log 12_scale "대량 데이터 성능 (1,000 / 10,000 / 100,000건)"
note "GitHub API는 한 번에 최대 100개라 실제로는 일어나지 않지만, 카드가 많아지면 어디가 느려지는지 측정한다."
run "$PY" tests/e2e.py scale
finish
