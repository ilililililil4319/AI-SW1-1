# 10. 배포 (GitHub Pages)

- 실행 시각: 2026-12-10 16:16:16 KST
- 스크립트: `scripts/10_deploy.sh`


## 배포 주소 응답

```text
$ curl -s -o /dev/null -w 'HTTP %{http_code}  %{url_effective}\n' https://ilililililil4319.github.io/AI-SW1-1/
HTTP 200  https://ilililililil4319.github.io/AI-SW1-1/
```

```text
$ curl -s 'https://ilililililil4319.github.io/AI-SW1-1/' | grep -o '<title>.*</title>'
<title>Haha | 포트폴리오</title>
```

```text
$ curl -s -o /dev/null -w 'HTTP %{http_code}  /css/style.css\n' https://ilililililil4319.github.io/AI-SW1-1/css/style.css
HTTP 200  /css/style.css
```

```text
$ curl -s -o /dev/null -w 'HTTP %{http_code}  /js/projects.js\n' https://ilililililil4319.github.io/AI-SW1-1/js/projects.js
HTTP 200  /js/projects.js
```

```text
$ curl -s -o /dev/null -w 'HTTP %{http_code}  /images/profile.jpg\n' https://ilililililil4319.github.io/AI-SW1-1/images/profile.jpg
HTTP 200  /images/profile.jpg
```


## 배포 주소에서 브라우저로 기능 확인 (진짜 GitHub API)

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python tests/e2e.py deploy --url https://ilililililil4319.github.io/AI-SW1-1/
브라우저: Chromium 159.0.8154.6, 주소: https://ilililililil4319.github.io/AI-SW1-1/

[배포 주소에서 확인: https://ilililililil4319.github.io/AI-SW1-1/]
✅ 페이지 열림 + 제목  (Haha | 포트폴리오)
✅ 섹션 5개 + footer
✅ CSS 적용됨 (nav가 flex)
✅ GitHub API → 카드 표시 (진짜 데이터)  (9개: AI-SW1-2, AI-SW1-1, E1-3, E1-2, E1-1)
✅ 다크 모드 → 새로고침 후 유지
✅ 스크롤 400px → 네비 배경 + 맨 위로 버튼
✅ 폼 빈 칸 제출 → 에러 문구 3개
✅ 페이지 스크립트 오류 0개
✅ 모바일: 햄버거 → 메뉴 열림

[결과] 9/9 통과
```


## 결과

- 확인 통과: 9개, 실패: 0개
