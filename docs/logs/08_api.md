# 8. 비동기 처리, API 연동

- 실행 시각: 2026-12-10 17:59:48 KST
- 스크립트: `scripts/08_api.sh`


## 진짜 GitHub API 한 번 불러 보기 (curl)

인증 없이 부르면 시간당 60회까지. 남은 횟수는 x-ratelimit-remaining 헤더로 보인다.

```text
$ curl -s -D /tmp/gh_headers.txt -o /tmp/gh_repos.json -w 'HTTP %{http_code}\n' 'https://api.github.com/users/ilililililil4319/repos?sort=updated&per_page=100'
HTTP 200
```

```text
$ grep -i -E '^x-ratelimit-(limit|remaining|reset)|^access-control-expose-headers' /tmp/gh_headers.txt
access-control-expose-headers: ETag, Link, Location, Retry-After, X-GitHub-OTP, X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Used, X-RateLimit-Resource, X-RateLimit-Reset, X-OAuth-Scopes, X-Accepted-OAuth-Scopes, X-Poll-Interval, X-GitHub-Media-Type, X-GitHub-SSO, X-GitHub-Request-Id, Deprecation, Sunset, Warning
x-ratelimit-limit: 60
x-ratelimit-remaining: 26
x-ratelimit-reset: 1796893952
```

(종료 코드 0 — 일부러 확인하는 실습이라 계속 진행)

```text
$ python3 -c '
import json
data = json.load(open('/tmp/gh_repos.json'))
if not isinstance(data, list):
    raise SystemExit(f'목록이 아닌 응답: {data}  → 한도 초과(403)면 1시간 뒤 다시 실행')
print(f'저장소 {len(data)}개 (포크 제외 {sum(not r["fork"] for r in data)}개)')
for r in data[:10]:
    print(f'- {r["name"]:<20} {str(r["language"]):<10} ★{r["stargazers_count"]}')
'
저장소 14개 (포크 제외 14개)
- AI-SW1-2             JavaScript ★0
- AI-SW1-1             Python     ★0
- E1-3                 Python     ★0
- E1-2                 Python     ★0
- E1-1                 Shell      ★0
- A1-3                 HTML       ★0
- AI-B1-2              None       ★0
- AI-B1-3              None       ★0
- AI-B1-1              None       ★0
- M1-2                 Jupyter Notebook ★0
```

(종료 코드 0 — 일부러 확인하는 실습이라 계속 진행)

- ✅ 진짜 GitHub API 응답이 저장소 목록(배열)

## 코드: fetch + async/await + try/catch

```text
$ grep -n -E 'const fetchRepos = async|await fetch|response.status === 403|const loadProjects = async|try \{|catch \(error\)' js/api.js js/projects.js
js/api.js:30:  try {
js/api.js:40:  try {
js/api.js:55:const fetchRepos = async ({ useCache = true } = {}) => {
js/api.js:66:  try {
js/api.js:67:    response = await fetch(API_URL, {
js/api.js:71:  } catch (error) {
js/api.js:78:  if (response.status === 403 || response.status === 429) {
js/projects.js:80:  const loadProjects = async ({ useCache = true } = {}) => {
js/projects.js:82:    try {
js/projects.js:83:      const repos = await fetchRepos({ useCache });
js/projects.js:89:    } catch (error) {
```


## 브라우저에서 상태별 확인 (가짜 응답으로 로딩/성공/403/404/500/끊김/빈 상태 만들기)

```text
$ ~/codyssey/AI-SW1-1/.venv/bin/python tests/e2e.py api
브라우저: Chromium 159.0.8154.6, 주소: http://127.0.0.1:35397/

[로딩 상태 (응답을 일부러 붙잡아 둠)]
✅ 스피너 + '로딩 중...'
✅ aria-busy=true (화면 낭독기에 로딩 알림)

[성공 상태]
✅ 카드 렌더링 (포크 제외)  (응답 6개 → 카드 4개)
✅ 스피너 사라짐
✅ 카드 이름 = 응답 순서 그대로  (AI-SW1-1, E1-3, E1-2, E1-1)
✅ 포크 저장소는 숨김
✅ 올인원 과정이 아닌 저장소(A1-3)는 숨김
✅ 설명 없는 저장소 → '설명이 아직 없습니다.'
✅ 설명 속 <script>는 글자로만 보임 (XSS 차단)
✅ 카드 링크는 새 탭 + rel=noopener
✅ 새로고침 → 캐시(10분) 사용, API 다시 안 부름  (API 호출 2번)

[에러 상태: 403 (시간당 60회 제한)]
✅ '프로젝트를 불러올 수 없습니다'
✅ 이유: 요청 한도 + 다시 시도할 시각  (GitHub API 요청 한도(시간당 60회)를 넘었습니다. 오후 06:29 이후에 다시 시도해 주세요.)
✅ [다시 시도] 버튼
✅ 카드 0개
✅ 다시 시도 클릭 → API 다시 호출 → 카드 표시  (API 호출 2번)

[에러 상태: 404 (없는 사용자)]
✅ 에러 문구 + 이유 + 다시 시도 버튼  (GitHub 사용자 "ilililililil4319"를 찾을 수 없습니다.)

[에러 상태: 500 (서버 오류)]
✅ 에러 문구 + 이유 + 다시 시도 버튼  (서버 응답 오류 (HTTP 500))

[에러 상태: 인터넷 끊김]
✅ 에러 문구 + 이유 + 다시 시도 버튼  (인터넷 연결을 확인해 주세요.)

[빈 상태: 저장소 0개]
✅ '표시할 프로젝트가 없습니다'
✅ 카드 0개, 필터 버튼 0개
✅ 페이지 스크립트 오류 0개

[결과] 22/22 통과
```


## 결과

- 확인 통과: 23개, 실패: 0개
