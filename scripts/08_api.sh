#!/usr/bin/env bash
# 08_api.sh — 요구사항 8. 비동기 처리, GitHub API (로딩/성공/에러/빈 상태, try/catch)
source "$(dirname "$0")/lib.sh"
need_venv
start_log 08_api "8. 비동기 처리, API 연동"
USER_ID="ilililililil4319"

section "진짜 GitHub API 한 번 불러 보기 (curl)"
note "인증 없이 부르면 시간당 60회까지. 남은 횟수는 x-ratelimit-remaining 헤더로 보인다."
run bash -c "curl -s -D /tmp/gh_headers.txt -o /tmp/gh_repos.json -w 'HTTP %{http_code}\n' 'https://api.github.com/users/$USER_ID/repos?sort=updated&per_page=100'"
try grep -i -E '^x-ratelimit-(limit|remaining|reset)|^access-control-expose-headers' /tmp/gh_headers.txt
try python3 -c "
import json
data = json.load(open('/tmp/gh_repos.json'))
if not isinstance(data, list):
    raise SystemExit(f'목록이 아닌 응답: {data}  → 한도 초과(403)면 1시간 뒤 다시 실행')
print(f'저장소 {len(data)}개 (포크 제외 {sum(not r[\"fork\"] for r in data)}개)')
for r in data[:10]:
    print(f'- {r[\"name\"]:<20} {str(r[\"language\"]):<10} ★{r[\"stargazers_count\"]}')
"
check "진짜 GitHub API 응답이 저장소 목록(배열)" "python3 -c \"import json,sys; sys.exit(0 if isinstance(json.load(open('/tmp/gh_repos.json')), list) else 1)\""

section "코드: fetch + async/await + try/catch"
run grep -n -E 'const fetchRepos = async|await fetch|response.status === 403|const loadProjects = async|try \{|catch \(error\)' js/api.js js/projects.js

section "브라우저에서 상태별 확인 (가짜 응답으로 로딩/성공/403/404/500/끊김/빈 상태 만들기)"
run "$PY" tests/e2e.py api
finish
