# 커밋과 브랜치 기록

- 실행 시각: 2026-12-10 18:00:57 KST
- 스크립트: `scripts/14_git.sh`


## 브랜치 그래프 (기능 브랜치 → main 병합)

```text
$ git log --graph --oneline --all -n 60
* a2f5e10 Docs: 비교표는 첫 화면 사진으로 줄이고, 겹치는 폼 사진 하나 삭제
* d2f09a1 Test: 자동 캡처에 첫 화면만 자른 사진(-top) 추가
* a1d522e Docs: app.js 반영 후 실행 로그 다시 기록
* c7b3cb4 Docs: 휴대폰 화면, 폼 에러 직접 확인 화면, 설명이 들어간 Projects 화면 추가
* 9d51662 Docs: app.js 구조와 사전평가 보완 제안 답 (19-6장)
*   4bcb3ea Merge: feature/app-entry (사전평가 보완: JS 시작점)
|\  
| * 0c49445 Test: app.js가 마지막에 로드되고 모든 init을 부르는지 확인
| * 9675c5a Feat: 앱 시작점 app.js 추가 (기능 파일은 init 함수만 정의), 프로필 이미지 lazy 로딩
|/  
* f8f6c50 Docs: 두 번째 실행 숫자 반영, API 응답 화면과 올인원 저장소 화면 추가
* deadaa6 Docs: 실행 로그 다시 기록 (올인원 저장소 필터 반영)
* 5a1ad58 Fix: 로그에서 인터넷 주소(IP)도 가리기
* 8168606 Docs: 올인원 저장소 필터 반영 후 실행 로그 다시 기록
* 508b568 Docs: 저장소 이름 규칙 반영, 지난 필터 화면 삭제
*   00a17ee Merge: feature/repo-filter (올인원 과정 저장소만)
|\  
| * ef3529f Test: 올인원 과정이 아닌 저장소가 숨겨지는지 확인
| * d4b4ee3 Feat: 올인원 과정 저장소만 보이기 (SHOW_REPO_PATTERN)
|/  
* cef281e Docs: 상태 로그 화면과 언어 필터 화면 추가
* 62fe112 Docs: Live Server 실행 화면 추가 (컴퓨터 이름 가림)
* dae3ffc Docs: README에 노트북 실행 결과와 Pages 화면 반영
* cd003d0 Fix: 로그의 명령 줄도 마스킹 (/home/사용자 → ~)
* 14f2ef7 Docs: 실행 로그와 자동 캡처 추가
* 0c752cb Docs: 프로필 이미지 출처와 경로 반영
* a0eec2c Feat: 프로필 이미지를 Haha 일러스트로 교체
* e06b345 Feat: 한 줄 소개 문구 변경 (업무자동화와 창업을 꿈꾸고 있어요)
* 3c1cdcb Docs: README 22장 (용어 설명, 흐름도, 체크리스트)
* c59365c Docs: 환경 세팅 안내 SETUP.md
* e409801 Test: 캡처할 때 웹 글꼴 사용, 타이핑 목표 문장은 화면에서 읽기
* 548b923 Feat: 닉네임 Haha와 한 줄 소개 반영
* 9c1feaf Chore: 요구사항별 실습 스크립트 01~14
* 6ce44d6 Chore: 실습 스크립트 공통 함수(lib.sh)와 테스트 도구 설치
*   7444334 Merge: test/e2e (자동 검사)
|\  
| * 31de076 Test: 브라우저 테스트 (playwright, 가짜 API 응답)
| * 1e7af12 Test: 파일 내용 검사 (구조, HTML, CSS, JS, ES6)
|/  
*   09371c7 Merge: feature/bonus (타이핑 효과)
|\  
| * 269fabd Feat: Hero 타이핑 효과 (보너스 2)
|/  
*   083a054 Merge: feature/contact-form (폼 UX)
|\  
| * 8975dfa Feat: 문의 폼 유효성 검사와 성공 메시지
|/  
*   faedb39 Merge: feature/github-api (API 연동과 상태별 UI)
|\  
| * 1b72a49 Feat: Projects 카드 렌더링, 로딩/에러/빈 상태, 언어 필터, 더 보기
| * 6d188d4 Feat: GitHub API 호출 (fetch, async/await, 10분 캐시, 403 처리)
|/  
*   9a1354f Merge: feature/interaction (인터랙션 a~f)
|\  
| * dc8fe2d Feat: 스크롤 애니메이션 (IntersectionObserver, threshold 0.2)
| * 02fce5d Feat: 스크롤 탑 버튼(300px), 네비게이션 배경 변경(60px)
| * 30872ea Feat: 햄버거 메뉴 토글과 부드러운 스크롤
| * 6eed26b Feat: 다크 모드 토글과 localStorage 저장
|/  
* 3d7c671 Feat: 설정값(config), 계산 함수(utils), 상태 저장소(store)
* 51e95fa Style: CSS 변수, 다크 모드 변수, 모바일 퍼스트 레이아웃
* 24b9f25 Feat: 시맨틱 HTML 뼈대와 섹션 6개 (Hero~Footer)
* 43ae970 Docs: README 뼈대, .gitignore, Live Server 설정
```


## 커밋 접두어별 개수

```text
$ git log --format=%s | sed -E 's/:.*//' | sort | uniq -c | sort -rn
     16 Docs
     15 Feat
      7 Merge
      6 Test
      2 Fix
      2 Chore
      1 Style
```


## 커밋마다 바뀐 파일 수 (한 커밋 = 한 목적)

```text
$ git log --no-merges --format='%h %s' --shortstat -n 40 | paste - - - | sed -E 's/ +/ /g' | cut -c1-120
a2f5e10 Docs: 비교표는 첫 화면 사진으로 줄이고, 겹치는 폼 사진 하나 삭제		 6 files changed, 7 insertions(+), 7 deletions(-)
d2f09a1 Test: 자동 캡처에 첫 화면만 자른 사진(-top) 추가		 1 file changed, 4 insertions(+)
a1d522e Docs: app.js 반영 후 실행 로그 다시 기록		 23 files changed, 128 insertions(+), 107 deletions(-)
c7b3cb4 Docs: 휴대폰 화면, 폼 에러 직접 확인 화면, 설명이 들어간 Projects 화면 추가		 4 files changed, 7 insertions(+), 1 deletion(-)
9d51662 Docs: app.js 구조와 사전평가 보완 제안 답 (19-6장)		 1 file changed, 37 insertions(+), 8 deletions(-)
0c49445 Test: app.js가 마지막에 로드되고 모든 init을 부르는지 확인		 1 file changed, 5 insertions(+)
9675c5a Feat: 앱 시작점 app.js 추가 (기능 파일은 init 함수만 정의), 프로필 이미지 lazy 로딩		 9 files changed, 45 insertions(+), 17 deletions(-)
f8f6c50 Docs: 두 번째 실행 숫자 반영, API 응답 화면과 올인원 저장소 화면 추가		 3 files changed, 11 insertions(+), 8 deletions(-)
deadaa6 Docs: 실행 로그 다시 기록 (올인원 저장소 필터 반영)		 24 files changed, 89 insertions(+), 55 deletions(-)
5a1ad58 Fix: 로그에서 인터넷 주소(IP)도 가리기		 2 files changed, 3 insertions(+), 2 deletions(-)
8168606 Docs: 올인원 저장소 필터 반영 후 실행 로그 다시 기록		 9 files changed, 41 insertions(+), 48 deletions(-)
508b568 Docs: 저장소 이름 규칙 반영, 지난 필터 화면 삭제		 1 file changed, 7 insertions(+), 5 deletions(-)
ef3529f Test: 올인원 과정이 아닌 저장소가 숨겨지는지 확인		 1 file changed, 11 insertions(+), 4 deletions(-)
d4b4ee3 Feat: 올인원 과정 저장소만 보이기 (SHOW_REPO_PATTERN)		 5 files changed, 7 insertions(+), 2 deletions(-)
cef281e Docs: 상태 로그 화면과 언어 필터 화면 추가		 3 files changed, 2 insertions(+)
62fe112 Docs: Live Server 실행 화면 추가 (컴퓨터 이름 가림)		 1 file changed, 0 insertions(+), 0 deletions(-)
dae3ffc Docs: README에 노트북 실행 결과와 Pages 화면 반영		 2 files changed, 28 insertions(+), 12 deletions(-)
cd003d0 Fix: 로그의 명령 줄도 마스킹 (/home/사용자 → ~)		 13 files changed, 17 insertions(+), 17 deletions(-)
14f2ef7 Docs: 실행 로그와 자동 캡처 추가		 26 files changed, 1152 insertions(+)
0c752cb Docs: 프로필 이미지 출처와 경로 반영		 3 files changed, 7 insertions(+), 6 deletions(-)
a0eec2c Feat: 프로필 이미지를 Haha 일러스트로 교체		 4 files changed, 2 insertions(+), 33 deletions(-)
e06b345 Feat: 한 줄 소개 문구 변경 (업무자동화와 창업을 꿈꾸고 있어요)		 2 files changed, 4 insertions(+), 4 deletions(-)
3c1cdcb Docs: README 22장 (용어 설명, 흐름도, 체크리스트)		 1 file changed, 732 insertions(+), 2 deletions(-)
c59365c Docs: 환경 세팅 안내 SETUP.md		 1 file changed, 103 insertions(+)
e409801 Test: 캡처할 때 웹 글꼴 사용, 타이핑 목표 문장은 화면에서 읽기		 1 file changed, 10 insertions(+), 8 deletions(-)
548b923 Feat: 닉네임 Haha와 한 줄 소개 반영		 2 files changed, 10 insertions(+), 9 deletions(-)
9c1feaf Chore: 요구사항별 실습 스크립트 01~14		 15 files changed, 257 insertions(+), 3 deletions(-)
6ce44d6 Chore: 실습 스크립트 공통 함수(lib.sh)와 테스트 도구 설치		 4 files changed, 199 insertions(+)
31de076 Test: 브라우저 테스트 (playwright, 가짜 API 응답)		 1 file changed, 674 insertions(+)
1e7af12 Test: 파일 내용 검사 (구조, HTML, CSS, JS, ES6)		 1 file changed, 183 insertions(+)
269fabd Feat: Hero 타이핑 효과 (보너스 2)		 2 files changed, 18 insertions(+)
8975dfa Feat: 문의 폼 유효성 검사와 성공 메시지		 2 files changed, 87 insertions(+)
1b72a49 Feat: Projects 카드 렌더링, 로딩/에러/빈 상태, 언어 필터, 더 보기		 2 files changed, 111 insertions(+)
6d188d4 Feat: GitHub API 호출 (fetch, async/await, 10분 캐시, 403 처리)		 2 files changed, 95 insertions(+)
dc8fe2d Feat: 스크롤 애니메이션 (IntersectionObserver, threshold 0.2)		 2 files changed, 26 insertions(+), 3 deletions(-)
02fce5d Feat: 스크롤 탑 버튼(300px), 네비게이션 배경 변경(60px)		 2 files changed, 42 insertions(+)
3d7c671 Feat: 설정값(config), 계산 함수(utils), 상태 저장소(store)		 4 files changed, 111 insertions(+)
30872ea Feat: 햄버거 메뉴 토글과 부드러운 스크롤		 2 files changed, 44 insertions(+)
51e95fa Style: CSS 변수, 다크 모드 변수, 모바일 퍼스트 레이아웃		 1 file changed, 823 insertions(+)
6eed26b Feat: 다크 모드 토글과 localStorage 저장		 2 files changed, 60 insertions(+)
```


## 작성자 (내 이름, 이메일 하나)

```text
$ git log --format='%an <%ae>' | sort | uniq -c
     49 ilililililil4319 <jlhk722@naver.com>
```

- ✅ 작성자 이메일이 하나로 통일
- ✅ 병합 커밋 있음 (브랜치 사용)

## 결과

- 확인 통과: 2개, 실패: 0개
