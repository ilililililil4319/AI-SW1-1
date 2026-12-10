# 5. 인터랙션 구현

- 실행 시각: 2026-12-10 16:15:55 KST
- 스크립트: `scripts/05_interaction.sh`


## 기준값 (js/config.js)

```text
$ grep -n -E THRESHOLD js/config.js
7:  NAV_SCROLL_THRESHOLD: 60, // 이만큼(px) 내리면 네비게이션 배경색 변경
8:  SCROLL_TOP_THRESHOLD: 300, // 이만큼(px) 내리면 맨 위로 버튼 표시
9:  REVEAL_THRESHOLD: 0.2, // 섹션이 20% 보이면 나타나는 애니메이션 시작
```


## 브라우저에서 클릭, 스크롤하며 확인

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python tests/e2e.py interaction
브라우저: Chromium 159.0.8154.6, 주소: http://127.0.0.1:36821/

[a. 햄버거 메뉴 (모바일 390px)]
✅ 처음: 메뉴 숨김, 햄버거 보임
✅ 햄버거 클릭 → 메뉴 보임 (.active, aria-expanded=true)
✅ 다시 클릭 → 메뉴 사라짐
✅ 메뉴에서 About 클릭 → 메뉴 닫히고 About으로 이동  (About 위치 64px, 헤더 높이 64px)
✅ Esc 키 → 메뉴 닫힘

[b. 부드러운 스크롤 (데스크톱)]
✅ Contact 클릭 0.12초 뒤 → 아직 이동 중 (한 번에 점프하지 않음)  (173px)
✅ 1.5초 뒤 → Contact 도착 (헤더 아래 또는 페이지 끝)  (scrollY 2505px)
✅ 주소창에 #contact 남음 (뒤로 가기 가능)

[c. 스크롤 탑 버튼 (기준 300px)]
✅ 299px → 버튼 숨김
✅ 300px → 버튼 보임
✅ 버튼 클릭 → 맨 위(0px)로 이동
✅ 맨 위에서는 버튼 다시 숨김

[d. 네비게이션 스타일 (기준 60px)]
✅ 59px → 기본 배경  (rgba(248, 250, 252, 0.6))
✅ 60px → 배경색 변경 (.is-scrolled)  (rgba(255, 255, 255, 0.95))

[f. 스크롤 애니메이션 (IntersectionObserver)]
✅ 임계값 threshold = 0.2 (0.2 이상)
✅ 맨 위: Contact 내용은 아직 안 보임 (opacity 0)  (0)
✅ Contact로 스크롤 → .is-visible, opacity 1

[e. 다크 모드 + localStorage]
✅ 처음: light  (rgb(248, 250, 252))
✅ 토글 클릭 → dark, 배경색 바뀜  (rgb(15, 23, 42))
✅ localStorage theme = dark
✅ 새로고침 후에도 dark 유지
✅ 다시 토글 → light, 새로고침 후에도 light
✅ 페이지 스크립트 오류 0개

[결과] 23/23 통과
```


## 결과

- 확인 통과: 23개, 실패: 0개
