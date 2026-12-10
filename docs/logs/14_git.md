# 커밋과 브랜치 기록

- 실행 시각: 2026-12-10 16:17:30 KST
- 스크립트: `scripts/14_git.sh`


## 브랜치 그래프 (기능 브랜치 → main 병합)

```text
$ git log --graph --oneline --all -n 60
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
     13 Feat
      5 Merge
      4 Docs
      3 Test
      2 Chore
      1 Style
```


## 커밋마다 바뀐 파일 수 (한 커밋 = 한 목적)

```text
$ git log --no-merges --format='%h %s' --shortstat -n 40 | paste - - - | sed -E 's/ +/ /g' | cut -c1-120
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
24b9f25 Feat: 시맨틱 HTML 뼈대와 섹션 6개 (Hero~Footer)		 3 files changed, 199 insertions(+)
43ae970 Docs: README 뼈대, .gitignore, Live Server 설정		 4 files changed, 26 insertions(+)
```


## 작성자 (내 이름, 이메일 하나)

```text
$ git log --format='%an <%ae>' | sort | uniq -c
     28 ilililililil4319 <jlhk722@naver.com>
```

- ✅ 작성자 이메일이 하나로 통일
- ✅ 병합 커밋 있음 (브랜치 사용)

## 결과

- 확인 통과: 2개, 실패: 0개
