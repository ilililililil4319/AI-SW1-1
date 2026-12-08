#!/usr/bin/env bash
# 00_env.sh — 실행 환경 기록 (버전은 README 6장에 옮겨 적는다)
source "$(dirname "$0")/lib.sh"
start_log 00_env "실행 환경"

section "운영체제"
run bash -c "grep PRETTY_NAME /etc/os-release"
run uname -srm

section "도구 버전"
run git --version
run python3 --version
run bash -c "curl --version | head -1"
if [ -x "$PY" ]; then
  run "$PY" -m playwright --version
else
  note "테스트 도구(.venv)가 아직 없습니다 → bash scripts/setup_test.sh"
fi

section "저장소"
run git remote -v
run git branch --show-current
run bash -c "git log --oneline | wc -l"

check "git 설치" "git --version"
check "python3 설치" "python3 --version"
check "curl 설치" "curl --version"
check "GitHub 저장소 연결 (origin)" "git remote -v | grep -q 'AI-SW1-1'"
finish
