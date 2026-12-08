# 환경 세팅 (Windows + WSL2 Ubuntu 기준)

이 문서는 저장소를 처음 받는 컴퓨터(집 PC, 노트북)에서 **사이트를 열어 보고, 실습 스크립트를 돌릴 수 있게** 만드는 순서입니다.
한 단계씩, 명령은 한 줄씩 입력합니다.

## 1. 준비물

| 도구 | 쓰는 곳 | 확인 명령 |
| --- | --- | --- |
| WSL2 Ubuntu | 명령 실행 | `wsl -l -v` (PowerShell) |
| VS Code + WSL 확장 | 코드 편집 | 왼쪽 아래 `WSL: Ubuntu` |
| Live Server 확장 | 저장하면<br>브라우저 자동 새로고침 | VS Code 오른쪽 아래<br>`Go Live` 버튼 |
| Git | 저장소 받기, 올리기 | `git --version` |
| Python 3 | 로컬 서버, 테스트 | `python3 --version` |
| Chrome | 사이트 확인 | 최신 버전 |

## 2. 저장소 받기

```bash
cd ~/codyssey
git clone git@github.com:ilililililil4319/AI-SW1-1.git
code AI-SW1-1
```

- 반드시 Ubuntu 쪽 폴더(`~/codyssey`)에 받습니다. Windows 폴더(`/mnt/c/...`)는 느리고 권한 문제가 생깁니다.
- VS Code 왼쪽 아래가 `WSL: Ubuntu`인지 확인합니다. 터미널이 `PS C:\...`로 시작하면 `wsl`부터 입력합니다.

## 3. Live Server로 열기

1. VS Code 왼쪽 **확장(Extensions)** → `Live Server` (Ritwick Dey) 설치
   - 저장소의 `.vscode/extensions.json`에 추천 확장으로 적어 두어서, 처음 열면 "설치할까요?" 알림이 뜹니다.
   - WSL 창에서는 **"Install in WSL: Ubuntu"** 버튼을 누릅니다.
2. `index.html`을 연 상태에서 오른쪽 아래 **Go Live** 클릭
3. 브라우저에 `http://127.0.0.1:5500/` 이 열립니다. (포트는 `.vscode/settings.json`에서 5500으로 고정)
4. CSS나 JS를 고치고 저장(`Ctrl + S`)하면 브라우저가 저절로 새로고침됩니다.

Live Server가 없을 때 같은 일을 하는 명령 (자동 새로고침만 없음):

```bash
python3 -m http.server 5500
```

브라우저 주소창에 `http://localhost:5500` → 끄려면 터미널에서 `Ctrl + C`.

## 4. 테스트 도구 설치 (처음 한 번)

실습 스크립트는 진짜 브라우저(Chromium)를 열어 클릭·입력·스크롤을 대신 해 봅니다.
그 도구(playwright)를 저장소 안 `.venv` 폴더에 설치합니다. (`.gitignore`로 GitHub에는 올라가지 않음)

```bash
bash scripts/setup_test.sh
```

중간에 `[중단]`과 함께 **sudo 명령**이 보이면, 그 한 줄만 따로 붙여 넣고 비밀번호를 입력한 뒤 다시 `bash scripts/setup_test.sh`를 실행합니다.

**"python3-venv가 없습니다"가 보이면** (비밀번호 질문):

```bash
sudo apt install -y python3-venv
```

**"Chromium에 필요한 리눅스 라이브러리가 없습니다"가 보이면** (비밀번호 질문):

```bash
sudo ~/codyssey/AI-SW1-1/.venv/bin/python -m playwright install-deps chromium
```

마지막 줄에 `Chromium ... 열기 성공`이 보이면 끝입니다.

## 5. 실습 스크립트 실행

```bash
bash scripts/00_env.sh
bash scripts/run_all.sh
```

- 마지막에 `완료!`가 나오면 성공, `[중단]`이면 그 화면을 캡처합니다.
- 결과는 `docs/logs/*.md`, 자동 캡처는 `docs/screenshots/auto/*.png`에 생깁니다.
- `10_deploy.sh`는 GitHub Pages가 켜진 뒤에 통과합니다. (7장)
- `08_api.sh`는 진짜 GitHub API를 한 번 부릅니다. 한 시간에 60번 제한이 있으니 여러 번 연속으로 돌리지 않습니다.

## 6. 브라우저 개발자 도구로 상태 흐름 보기

1. 주소 끝에 `?debug=1`을 붙여 엽니다. 예) `http://127.0.0.1:5500/?debug=1`
2. `F12` → **Console** 탭
3. 다크 모드 버튼, 필터 버튼, 폼 제출을 눌러 보면 `[state] 다크 모드 토글 → theme=dark` 같은 줄이 찍힙니다.
4. **Network** 탭에서 `repos?sort=updated` 요청을 누르면 응답(JSON)과 `x-ratelimit-remaining`(남은 횟수)이 보입니다.

## 7. GitHub Pages 배포 (저장소 주인이 한 번)

1. GitHub 저장소 → **Settings** → 왼쪽 **Pages**
2. **Build and deployment** → Source: `Deploy from a branch`
3. Branch: `main`, 폴더: `/ (root)` → **Save**
4. 1~2분 뒤 위쪽에 `Your site is live at https://ilililililil4319.github.io/AI-SW1-1/`
5. 그 뒤로는 `main`에 push할 때마다 자동으로 다시 배포됩니다. (저장소 **Actions** 탭의 `pages build and deployment`)

## 8. 리허설·시연 뒤 정리

```bash
git restore docs/logs docs/screenshots/auto
```

노트북이나 교육장에서 돌린 로그는 제출 로그가 아니므로 되돌립니다.
