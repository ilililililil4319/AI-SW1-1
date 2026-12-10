"""e2e.py — 진짜 브라우저(Chromium)를 열어 사람처럼 클릭·입력·스크롤하며 확인한다.

사용법: python tests/e2e.py <그룹> [--url 주소]
그룹: unit, responsive, interaction, form, api, state, bonus, scale, screenshots, deploy
  --url 을 주지 않으면 이 폴더를 작은 웹 서버(http://127.0.0.1:임의포트)로 띄워서 연다.
  GitHub API는 기본적으로 "가짜 응답(mock)"으로 바꿔 끼운다 → 시간당 60회 제한에 걸리지 않고,
  로딩/에러/빈 상태를 원하는 대로 만들 수 있다. (deploy, screenshots는 진짜 API 사용)
결과: 항목마다 ✅/❌ 한 줄, 하나라도 ❌면 종료 코드 1
"""

import functools
import http.server
import json
import os
import socketserver
import sys
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "docs" / "screenshots" / "auto"
API = "https://api.github.com/**"

DESKTOP = {"width": 1280, "height": 800}
MOBILE = {"width": 390, "height": 844}

# 가짜 GitHub 응답: 실제 저장소 이름을 본떠 만들었다 (포크 1개, 위험한 글자가 든 설명 1개 포함)
REPOS = [
    {"name": "AI-SW1-1", "description": "순수 HTML, CSS, JS 반응형 포트폴리오", "html_url": "https://github.com/ilililililil4319/AI-SW1-1",
     "language": "HTML", "stargazers_count": 1, "updated_at": "2026-12-08T03:00:00Z", "fork": False},
    {"name": "E1-3", "description": "Mini NPU 시뮬레이터 (MAC 연산)", "html_url": "https://github.com/ilililililil4319/E1-3",
     "language": "Python", "stargazers_count": 2, "updated_at": "2026-12-01T03:00:00Z", "fork": False},
    {"name": "E1-2", "description": "터미널 퀴즈 게임 <script>alert(1)</script>", "html_url": "https://github.com/ilililililil4319/E1-2",
     "language": "Python", "stargazers_count": 3, "updated_at": "2026-11-17T03:00:00Z", "fork": False},
    {"name": "E1-1", "description": None, "html_url": "https://github.com/ilililililil4319/E1-1",
     "language": "Shell", "stargazers_count": 0, "updated_at": "2026-11-09T03:00:00Z", "fork": False},
    {"name": "forked-repo", "description": "포크한 저장소 (화면에 나오면 안 됨)", "html_url": "https://github.com/x/forked",
     "language": "JavaScript", "stargazers_count": 99, "updated_at": "2026-10-01T03:00:00Z", "fork": True},
    {"name": "A1-3", "description": "네이티브 과정 저장소 (화면에 나오면 안 됨)", "html_url": "https://github.com/x/A1-3",
     "language": "Java", "stargazers_count": 5, "updated_at": "2026-08-01T03:00:00Z", "fork": False},
]
SHOWN = ("E1-", "AI-SW")  # js/config.js SHOW_REPO_PATTERN과 같은 규칙
OWN = [r for r in REPOS if not r["fork"] and r["name"].startswith(SHOWN)]

results = []


def ok(desc, cond, detail=""):
    results.append(bool(cond))
    print(f"{'✅' if cond else '❌'} {desc}" + (f"  ({detail})" if detail != "" else ""))


def title(text):
    print(f"\n[{text}]")


# ------------------------------------------------------------------ 준비 도구
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def start_server():
    handler = functools.partial(QuietHandler, directory=str(ROOT))
    server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}/"


def fake_repos(n):
    langs = ["Python", "JavaScript", "HTML", "Shell", "CSS", None]
    return [{"name": f"E9-{i}", "description": f"설명 {i}", "html_url": f"https://github.com/u/repo-{i}",
             "language": langs[i % len(langs)], "stargazers_count": i % 50,
             "updated_at": "2026-12-01T00:00:00Z", "fork": False} for i in range(n)]


class Mock:
    """GitHub API 요청을 가로채 원하는 응답을 돌려준다. hold=True면 응답을 보류(로딩 상태 유지)."""

    def __init__(self, page, status=200, body=None, headers=None, hold=False, fail=False):
        self.status, self.body, self.headers = status, REPOS if body is None else body, headers or {}
        self.hold, self.fail, self.calls, self.waiting = hold, fail, 0, []
        page.route(API, self.handle)

    def handle(self, route):
        self.calls += 1
        if self.hold:
            self.waiting.append(route)
        elif self.fail:
            route.abort("internetdisconnected")
        else:
            route.fulfill(status=self.status, content_type="application/json",
                          headers={"Access-Control-Allow-Origin": "*",  # 진짜 GitHub처럼 한도 헤더를 브라우저에 공개
                                   "Access-Control-Expose-Headers": "x-ratelimit-limit, x-ratelimit-remaining, x-ratelimit-reset",
                                   **self.headers}, body=json.dumps(self.body))

    def release(self):
        self.hold = False
        for route in self.waiting:
            self.handle(route)
        self.waiting = []


def new_page(browser, base, viewport=DESKTOP, scheme="light", query="", mock=True, fonts=False, **mock_args):
    """새 창(쿠키·localStorage가 비어 있음)을 열고, 필요하면 API를 가짜로 바꾼 뒤 페이지를 연다.
    fonts=False면 Google Fonts를 막아 빠르게 (캡처할 때만 True로 진짜 글꼴 사용)"""
    context = browser.new_context(viewport=viewport, color_scheme=scheme)
    page = context.new_page()
    page.state_logs, page.errors = [], []
    page.on("console", lambda m: m.text.startswith("[state]") and page.state_logs.append(m.text))
    page.on("pageerror", lambda e: page.errors.append(str(e)))
    if not fonts:
        page.route("https://fonts.googleapis.com/**", lambda r: r.abort())  # 글꼴은 동작 확인에 필요 없음
        page.route("https://fonts.gstatic.com/**", lambda r: r.abort())
    page.mock = Mock(page, **mock_args) if mock else None
    page.goto(base + query)
    return page


def scroll_to(page, y):
    page.evaluate(f"window.scrollTo({{top: {y}, behavior: 'instant'}})")
    page.wait_for_timeout(150)  # requestAnimationFrame 한 번 기다리기


def has_class(page, selector, name):
    return page.eval_on_selector(selector, f"el => el.classList.contains('{name}')")


def card_count(page):
    return page.locator(".project-card").count()


def wait_cards(page, n=None, timeout=5000):
    if n is None:
        page.wait_for_function("document.querySelectorAll('.project-card').length > 0", timeout=timeout)
    else:
        page.wait_for_function(f"document.querySelectorAll('.project-card').length === {n}", timeout=timeout)


# ------------------------------------------------------------------ 그룹별 확인
def check_unit(browser, base):
    """utils.js의 계산 함수만 따로 불러 입력 → 결과 확인"""
    page = new_page(browser, base)
    cases = [
        ("escapeHtml('<b>\"안녕\"</b>')", "&lt;b&gt;&quot;안녕&quot;&lt;/b&gt;"),
        ("isValidEmail('you@example.com')", True),
        ("isValidEmail('you@example')", False),
        ("isValidEmail('you example@a.com')", False),
        ("isValidEmail('  you@example.com  ')", True),
        ("Object.keys(validateContact({name:'', email:'', message:''}))", ["name", "email", "message"]),
        ("validateContact({name:'홍', email:'a@b', message:'1234567890'}).email",
         "이메일 형식이 올바르지 않습니다. 예) you@example.com"),
        ("validateContact({name:'홍', email:'a@b.co', message:'짧아요'}).message", "메시지는 10자 이상 적어 주세요."),
        ("validateContact({name:'홍', email:'a@b.co', message:'열 글자가 넘는 메시지'})", {}),
        ("validateContact({name:'   ', email:'a@b.co', message:'열 글자가 넘는 메시지'}).name", "이름을 입력해 주세요."),
        (f"getLanguages({json.dumps(REPOS)})", ["전체", "HTML", "Java", "JavaScript", "Python", "Shell"]),
        (f"filterRepos({json.dumps(REPOS)}, 'Python').map(r => r.name)", ["E1-3", "E1-2"]),
        (f"filterRepos({json.dumps(REPOS)}, '전체').length", 6),
        ("['AI-SW1-1', 'AI-SW1-2', 'E1-3', 'A1-3', 'AI-B1-1', 'M1-2', 'mission2'].filter(n => CONFIG.SHOW_REPO_PATTERN.test(n))",
         ["AI-SW1-1", "AI-SW1-2", "E1-3"]),
        ("isShownRepo({name: 'E1-1', fork: true}, CONFIG.SHOW_REPO_PATTERN)", False),
        ("getLanguages([])", ["전체"]),
    ]
    title("utils.js 순수 함수")
    for expr, expected in cases:
        got = page.evaluate(expr)
        shown = expr if len(expr) < 70 else expr[:67] + "..."
        ok(f"{shown} → {json.dumps(got, ensure_ascii=False)}", got == expected)
    ok("페이지 스크립트 오류 0개", not page.errors, "; ".join(page.errors))


def check_responsive(browser, base):
    title("화면 폭별 레이아웃 (가짜 API 4개 저장소)")
    for width in [375, 767, 768, 1023, 1024, 1440]:
        page = new_page(browser, base, viewport={"width": width, "height": 900})
        wait_cards(page)
        info = page.evaluate("""() => {
          const cols = (sel) => getComputedStyle(document.querySelector(sel)).gridTemplateColumns.split(' ').length;
          const visible = (sel) => getComputedStyle(document.querySelector(sel)).display !== 'none';
          return {
            hamburger: visible('#hamburger'),
            menuInline: getComputedStyle(document.querySelector('#nav-menu')).position === 'static',
            skills: cols('.skills__grid'),
            projects: cols('#projects-grid'),
            overflow: document.documentElement.scrollWidth > window.innerWidth,
          };
        }""")
        mobile = width < 768
        ok(f"{width:>4}px: 햄버거 {'보임' if info['hamburger'] else '숨김'}, 메뉴 {'가로' if info['menuInline'] else '접힘'}, "
           f"Skills {info['skills']}열, Projects {info['projects']}열, 가로 넘침 {'있음' if info['overflow'] else '없음'}",
           info["hamburger"] == mobile and info["menuInline"] != mobile and not info["overflow"])
        page.context.close()


def check_interaction(browser, base):
    title("a. 햄버거 메뉴 (모바일 390px)")
    page = new_page(browser, base, viewport=MOBILE)
    menu, burger = "#nav-menu", "#hamburger"
    ok("처음: 메뉴 숨김, 햄버거 보임", not page.is_visible(menu + " a") and page.is_visible(burger))
    page.click(burger)
    page.wait_for_timeout(350)
    ok("햄버거 클릭 → 메뉴 보임 (.active, aria-expanded=true)",
       has_class(page, menu, "active") and page.is_visible(menu + " a") and page.get_attribute(burger, "aria-expanded") == "true")
    page.click(burger)
    page.wait_for_timeout(350)
    ok("다시 클릭 → 메뉴 사라짐", not has_class(page, menu, "active") and not page.is_visible(menu + " a"))
    page.click(burger)
    page.wait_for_timeout(350)
    page.click(f"{menu} a[href='#about']")
    page.wait_for_timeout(1200)
    about_top = page.evaluate("document.querySelector('#about').getBoundingClientRect().top")
    ok("메뉴에서 About 클릭 → 메뉴 닫히고 About으로 이동", not has_class(page, menu, "active") and abs(about_top - 64) < 30,
       f"About 위치 {about_top:.0f}px, 헤더 높이 64px")
    page.click(burger)
    page.keyboard.press("Escape")
    ok("Esc 키 → 메뉴 닫힘", not has_class(page, menu, "active"))
    page.context.close()

    title("b. 부드러운 스크롤 (데스크톱)")
    page = new_page(browser, base)
    page.click("nav a[href='#contact']")
    page.wait_for_timeout(120)
    middle = page.evaluate("window.scrollY")
    page.wait_for_timeout(1500)
    final = page.evaluate("window.scrollY")
    ok("Contact 클릭 0.12초 뒤 → 아직 이동 중 (한 번에 점프하지 않음)", 0 < middle < final, f"{middle:.0f}px")
    arrived = page.evaluate("""() => {
      const top = document.querySelector('#contact').getBoundingClientRect().top;
      const atBottom = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
      return Math.abs(top - 64) < 30 || atBottom;  // Contact는 마지막 섹션이라 페이지 끝에서 멈출 수 있다
    }""")
    ok("1.5초 뒤 → Contact 도착 (헤더 아래 또는 페이지 끝)", arrived, f"scrollY {final:.0f}px")
    ok("주소창에 #contact 남음 (뒤로 가기 가능)", page.url.endswith("#contact"))

    title("c. 스크롤 탑 버튼 (기준 300px)")
    scroll_to(page, 299)
    ok("299px → 버튼 숨김", not has_class(page, "#scroll-top", "is-visible"))
    scroll_to(page, 300)
    ok("300px → 버튼 보임", has_class(page, "#scroll-top", "is-visible"))
    page.wait_for_timeout(300)
    page.click("#scroll-top")
    page.wait_for_timeout(1500)
    ok("버튼 클릭 → 맨 위(0px)로 이동", page.evaluate("window.scrollY") == 0)
    page.wait_for_timeout(200)
    ok("맨 위에서는 버튼 다시 숨김", not has_class(page, "#scroll-top", "is-visible"))

    title("d. 네비게이션 스타일 (기준 60px)")
    scroll_to(page, 59)
    bg59 = page.evaluate("getComputedStyle(document.querySelector('.header')).backgroundColor")
    ok("59px → 기본 배경", not has_class(page, ".header", "is-scrolled"), bg59)
    scroll_to(page, 60)
    page.wait_for_timeout(300)
    bg60 = page.evaluate("getComputedStyle(document.querySelector('.header')).backgroundColor")
    ok("60px → 배경색 변경 (.is-scrolled)", has_class(page, ".header", "is-scrolled") and bg59 != bg60, bg60)

    page.context.close()

    title("f. 스크롤 애니메이션 (IntersectionObserver)")
    page = new_page(browser, base)
    threshold = page.evaluate("CONFIG.REVEAL_THRESHOLD")
    ok(f"임계값 threshold = {threshold} (0.2 이상)", threshold >= 0.2)
    ok("맨 위: Contact 내용은 아직 안 보임 (opacity 0)", not has_class(page, "#contact .reveal", "is-visible"),
       page.evaluate("getComputedStyle(document.querySelector('#contact .reveal')).opacity"))
    page.evaluate("document.querySelector('#contact').scrollIntoView({behavior: 'instant'})")
    page.wait_for_timeout(900)
    ok("Contact로 스크롤 → .is-visible, opacity 1", has_class(page, "#contact .reveal", "is-visible")
       and page.evaluate("getComputedStyle(document.querySelector('#contact .reveal')).opacity") == "1")
    page.context.close()

    title("e. 다크 모드 + localStorage")
    page = new_page(browser, base)
    theme = lambda: page.get_attribute("html", "data-theme")
    bg = lambda: page.evaluate("getComputedStyle(document.body).backgroundColor")
    bg_light = bg()
    ok("처음: light", theme() == "light", bg_light)
    page.click("#theme-toggle")
    page.wait_for_timeout(400)
    ok("토글 클릭 → dark, 배경색 바뀜", theme() == "dark" and bg() != bg_light, bg())
    ok("localStorage theme = dark", page.evaluate("localStorage.getItem('theme')") == "dark")
    page.reload()
    page.wait_for_timeout(300)
    ok("새로고침 후에도 dark 유지", theme() == "dark")
    page.click("#theme-toggle")
    page.reload()
    page.wait_for_timeout(300)
    ok("다시 토글 → light, 새로고침 후에도 light", theme() == "light" and page.evaluate("localStorage.getItem('theme')") == "light")
    ok("페이지 스크립트 오류 0개", not page.errors, "; ".join(page.errors))
    page.context.close()


def check_form(browser, base):
    page = new_page(browser, base)
    page.evaluate("document.querySelector('#contact').scrollIntoView({behavior: 'instant'})")
    err = lambda f: page.text_content(f"#{f}-error")
    invalid = lambda f: page.get_attribute(f"#{f}", "aria-invalid") == "true"
    url_before = page.url

    title("빈 칸으로 제출")
    page.click(".form__submit")
    page.wait_for_timeout(200)
    for field in ["name", "email", "message"]:
        ok(f"{field}: 에러 문구 + 빨간 테두리", err(field) and invalid(field), err(field))
    ok("preventDefault → 페이지 이동/새로고침 없음", page.url == url_before)
    ok("첫 번째 틀린 칸(이름)으로 커서 이동", page.evaluate("document.activeElement.id") == "name")
    gap = page.evaluate("""() => {
      const input = document.querySelector('#email').getBoundingClientRect();
      const error = document.querySelector('#email-error').getBoundingClientRect();
      return Math.round(error.top - input.bottom);
    }""")
    ok("에러 문구가 입력칸 바로 아래", 0 <= gap <= 12, f"입력칸과 {gap}px 차이")

    title("형식 검사")
    page.fill("#name", "홍길동")
    page.fill("#email", "hong@example")
    page.fill("#message", "안녕하세요")
    page.click(".form__submit")
    page.wait_for_timeout(200)
    ok("이름을 채우면 이름 에러 사라짐", err("name") == "" and not invalid("name"))
    ok("hong@example → 이메일 형식 에러", "형식" in err("email"), err("email"))
    ok("5글자 메시지 → 10자 이상 에러", "10자" in err("message"), err("message"))

    title("입력하는 동안 다시 검사 (input 이벤트)")
    page.fill("#email", "hong@example.com")
    page.wait_for_timeout(100)
    ok("이메일을 고치는 순간 이메일 에러 사라짐 (제출 전)", err("email") == "" and err("message") != "")
    page.fill("#message", "포트폴리오 잘 봤습니다!")
    page.wait_for_timeout(100)
    ok("메시지를 고치면 메시지 에러도 사라짐", err("message") == "")

    title("올바르게 제출")
    page.click(".form__submit")
    page.wait_for_timeout(100)
    ok("보내는 중... + 버튼 잠금 (두 번 클릭 방지)", page.text_content("#form-result") == "보내는 중..." and page.is_disabled(".form__submit"))
    page.wait_for_timeout(900)
    ok("성공 메시지 표시", "접수되었습니다" in page.text_content("#form-result") or "전송되었습니다" in page.text_content("#form-result"),
       page.text_content("#form-result"))
    ok("입력칸 비움 (form.reset)", page.input_value("#name") == "" and page.input_value("#message") == "")
    ok("페이지 이동 없음", page.url == url_before)
    page.context.close()


def check_api(browser, base):
    title("로딩 상태 (응답을 일부러 붙잡아 둠)")
    page = new_page(browser, base, hold=True)
    page.wait_for_selector(".spinner", timeout=3000)
    ok("스피너 + '로딩 중...'", page.is_visible(".spinner") and "로딩 중..." in page.text_content("#projects-status"))
    ok("aria-busy=true (화면 낭독기에 로딩 알림)", page.get_attribute("#projects-grid", "aria-busy") == "true")
    page.mock.release()

    title("성공 상태")
    wait_cards(page)
    ok("카드 렌더링 (포크 제외)", card_count(page) == len(OWN), f"응답 {len(REPOS)}개 → 카드 {card_count(page)}개")
    ok("스피너 사라짐", not page.is_visible(".spinner"))
    names = page.eval_on_selector_all(".project-card__title a", "els => els.map(e => e.textContent)")
    ok("카드 이름 = 응답 순서 그대로", names == [r["name"] for r in OWN], ", ".join(names))
    ok("포크 저장소는 숨김", "forked-repo" not in names)
    ok("올인원 과정이 아닌 저장소(A1-3)는 숨김", "A1-3" not in names)
    ok("설명 없는 저장소 → '설명이 아직 없습니다.'", "설명이 아직 없습니다." in page.text_content("#projects-grid"))
    ok("설명 속 <script>는 글자로만 보임 (XSS 차단)",
       "<script>alert(1)</script>" in page.text_content("#projects-grid") and page.locator("#projects-grid script").count() == 0)
    ok("카드 링크는 새 탭 + rel=noopener", page.get_attribute(".project-card__title a", "rel") == "noopener noreferrer")
    calls = page.mock.calls
    page.reload()
    wait_cards(page)
    ok(f"새로고침 → 캐시({page.evaluate('CONFIG.CACHE_MINUTES')}분) 사용, API 다시 안 부름", page.mock.calls == calls,
       f"API 호출 {page.mock.calls}번")
    page.context.close()

    title("에러 상태: 403 (시간당 60회 제한)")
    reset = int(time.time()) + 1800
    page = new_page(browser, base, status=403, body={"message": "API rate limit exceeded"},
                    headers={"x-ratelimit-remaining": "0", "x-ratelimit-reset": str(reset)})
    page.wait_for_selector(".state--error")
    status_text = page.text_content("#projects-status")
    ok("'프로젝트를 불러올 수 없습니다'", "프로젝트를 불러올 수 없습니다" in status_text)
    ok("이유: 요청 한도 + 다시 시도할 시각", "60회" in status_text and "이후에 다시 시도" in status_text,
       page.text_content(".state__detail").strip())
    ok("[다시 시도] 버튼", page.is_visible("[data-action='retry']"))
    ok("카드 0개", card_count(page) == 0)
    page.mock.status, page.mock.body = 200, REPOS
    page.click("[data-action='retry']")
    wait_cards(page)
    ok("다시 시도 클릭 → API 다시 호출 → 카드 표시", card_count(page) == len(OWN), f"API 호출 {page.mock.calls}번")
    page.context.close()

    for label, kwargs, expect in [
        ("404 (없는 사용자)", {"status": 404, "body": {"message": "Not Found"}}, "찾을 수 없습니다"),
        ("500 (서버 오류)", {"status": 500, "body": {}}, "HTTP 500"),
        ("인터넷 끊김", {"fail": True}, "인터넷 연결"),
    ]:
        title(f"에러 상태: {label}")
        page = new_page(browser, base, **kwargs)
        page.wait_for_selector(".state--error")
        detail = page.text_content(".state__detail").strip()
        ok(f"에러 문구 + 이유 + 다시 시도 버튼", expect in detail and page.is_visible("[data-action='retry']"), detail)
        page.context.close()

    title("빈 상태: 저장소 0개")
    page = new_page(browser, base, body=[])
    page.wait_for_selector(".state--empty")
    ok("'표시할 프로젝트가 없습니다'", "표시할 프로젝트가 없습니다" in page.text_content("#projects-status"))
    ok("카드 0개, 필터 버튼 0개", card_count(page) == 0 and page.locator(".filter__btn").count() == 0)
    ok("페이지 스크립트 오류 0개", not page.errors, "; ".join(page.errors))
    page.context.close()


def check_state(browser, base):
    title("?debug=1 로 연 뒤 사용자 행동 → Console에 찍힌 상태 변화")
    page = new_page(browser, base, query="?debug=1", hold=True)
    page.wait_for_timeout(300)
    page.mock.release()
    wait_cards(page)
    page.click("#theme-toggle")
    page.click(".filter__btn[data-lang='Python']")
    page.evaluate("document.querySelector('#contact').scrollIntoView({behavior: 'instant'})")
    page.wait_for_timeout(200)
    page.click(".form__submit")
    page.fill("#name", "홍길동")
    page.wait_for_timeout(200)
    for line in page.state_logs:
        print("   " + line)
    logs = "\n".join(page.state_logs)
    flows = [
        ("1. 다크 모드: 토글 클릭 → theme 상태 → 전체 색 변경", "다크 모드 토글 → theme=dark", page.get_attribute("html", "data-theme") == "dark"),
        ("2. API: 호출 → loading → success → 카드", "status:success", card_count(page) > 0),
        ("3. 폼: 제출/입력 → errors 상태 → 에러 문구 표시/숨김", "제출 실패", page.text_content("#name-error") == ""),
        ("4. 필터: 버튼 클릭 → filter 상태 → 목록 변경", "필터 Python → filter=Python", card_count(page) == 2),
    ]
    for desc, needle, screen in flows:
        ok(desc, needle in logs and screen)
    ok("API 흐름 순서: loading 다음에 success", logs.find("status:loading") < logs.find("status:success"))
    page.context.close()


def check_bonus(browser, base):
    title("보너스 1. 언어별 필터 (array.filter)")
    page = new_page(browser, base)
    wait_cards(page)
    buttons = page.eval_on_selector_all(".filter__btn", "els => els.map(e => e.textContent)")
    ok("필터 버튼 = 전체 + 응답에 있는 언어 (포크 언어 제외)", buttons == ["전체", "HTML", "Python", "Shell"], " | ".join(buttons))
    page.click(".filter__btn[data-lang='Python']")
    langs = page.eval_on_selector_all(".project-card__lang", "els => els.map(e => e.textContent)")
    ok("Python 클릭 → Python 카드만", langs == ["Python", "Python"], ", ".join(langs))
    ok("누른 버튼 강조 (aria-pressed=true)", page.get_attribute(".filter__btn[data-lang='Python']", "aria-pressed") == "true")
    page.click(".filter__btn[data-lang='전체']")
    ok("전체 클릭 → 다시 모든 카드", card_count(page) == len(OWN))
    page.context.close()

    title("보너스 2. 타이핑 효과")
    page = new_page(browser, base)
    full = page.text_content(".hero__typing .sr-only")  # 화면 낭독기용 전체 문장 = 타이핑 목표
    early = page.text_content("#typing-text")
    page.wait_for_timeout(len(full) * 90 + 800)
    ok("처음엔 일부 글자만", len(early) < len(full), f"'{early}'")
    ok("시간이 지나면 문장 완성", page.text_content("#typing-text") == full)
    ok("화면 낭독기용 전체 문장(sr-only) 따로 있음", len(full) > 5, full)
    page.context.close()

    title("보너스 3. 폼 실제 전송 (Formspree) - 전송 코드 확인")
    configured = new_page(browser, base).evaluate("CONFIG.FORMSPREE_ID")
    print(f"   현재 설정 FORMSPREE_ID = '{configured}'" + (" (비어 있음 → 사이트는 데모 모드)" if not configured else ""))
    context = browser.new_context(viewport=DESKTOP)
    page = context.new_page()
    page.route(API, lambda r: r.fulfill(status=200, content_type="application/json", body="[]"))
    config = (ROOT / "js/config.js").read_text(encoding="utf-8")
    page.route("**/js/config.js", lambda r: r.fulfill(content_type="text/javascript",
               body=config.replace("FORMSPREE_ID: ''", "FORMSPREE_ID: 'test123'")))
    sent = []
    page.route("https://formspree.io/**", lambda r: (sent.append((r.request.method, r.request.url, r.request.post_data)),
                                                       r.fulfill(status=200, content_type="application/json", body='{"ok":true}')))
    page.goto(base)
    page.fill("#name", "홍길동")
    page.fill("#email", "hong@example.com")
    page.fill("#message", "Formspree 전송 테스트입니다.")
    page.click(".form__submit")
    page.wait_for_timeout(500)
    ok("ID를 넣으면 formspree.io로 POST 전송", sent and sent[0][0] == "POST" and sent[0][1].endswith("/f/test123"),
       sent[0][1] if sent else "요청 없음")
    ok("보낸 내용(JSON)에 이름·이메일·메시지", sent and json.loads(sent[0][2]) == {"name": "홍길동", "email": "hong@example.com", "message": "Formspree 전송 테스트입니다."})
    ok("응답 200 → '전송되었습니다'", "전송되었습니다" in page.text_content("#form-result"))
    context.close()

    title("보너스 4. 시스템 다크 모드 감지 (prefers-color-scheme)")
    page = new_page(browser, base, scheme="dark")
    ok("저장값 없음 + 시스템 다크 → dark로 시작", page.get_attribute("html", "data-theme") == "dark")
    page.emulate_media(color_scheme="light")
    page.wait_for_timeout(200)
    ok("시스템을 light로 바꾸면 따라감 (저장값 없을 때)", page.get_attribute("html", "data-theme") == "light")
    page.click("#theme-toggle")
    page.emulate_media(color_scheme="light")
    page.reload()
    ok("직접 고른 값(dark)이 있으면 시스템보다 우선", page.get_attribute("html", "data-theme") == "dark")
    page.context.close()


def check_scale(browser, base):
    title("더 보기 (한 번에 9개씩)")
    page = new_page(browser, base, body=fake_repos(20))
    wait_cards(page)
    counts = [card_count(page)]
    for _ in range(2):
        page.click("[data-action='more']")
        counts.append(card_count(page))
    ok("20개 → 9 → 18 → 20, 마지막엔 버튼 사라짐", counts == [9, 18, 20] and page.locator("[data-action='more']").count() == 0,
       " → ".join(map(str, counts)))
    page.context.close()

    title("대량 데이터 렌더링 시간 (가짜 저장소 N개를 상태에 넣고 화면 반영까지, 3회 중 가운데 값)")
    page = new_page(browser, base, body=[])
    page.wait_for_selector(".state--empty")
    print(f"   {'N':>7} | {'9개만(더 보기)':>12} | {'전체 카드':>10} | {'필터 계산':>9} | 화면 카드 수")
    rows = []
    for n in [1_000, 10_000, 100_000]:
        timing = page.evaluate("""(n) => {
          const langs = ['Python', 'JavaScript', 'HTML', 'Shell', 'CSS', null];
          const items = Array.from({length: n}, (_, i) => ({name: `repo-${i}`, description: `설명 ${i}`,
            html_url: `https://github.com/u/repo-${i}`, language: langs[i % 6], stargazers_count: i % 50,
            updated_at: '2026-12-01T00:00:00Z', fork: false}));
          const median = (f) => { const t = [f(), f(), f()].sort((a, b) => a - b); return t[1]; };
          const measure = (patch) => () => {
            store.setState({projects: {status: 'idle', items: [], error: ''}, visibleCount: 9});
            const t0 = performance.now();
            store.setState({projects: {status: 'success', items, error: ''}, filter: '전체', ...patch});
            document.body.offsetHeight;  // 브라우저가 실제로 배치(layout)까지 끝내게 강제
            return performance.now() - t0;
          };
          const paged = median(measure({visibleCount: 9}));
          const pagedCards = document.querySelectorAll('.project-card').length;
          const all = n <= 10000 ? median(measure({visibleCount: n})) : null;
          const filterMs = median(() => { const t0 = performance.now(); filterRepos(items, 'Python'); getLanguages(items); return performance.now() - t0; });
          store.setState({projects: {status: 'success', items: [], error: ''}, visibleCount: 9});
          return {paged, pagedCards, all, filterMs};
        }""", n)
        all_text = f"{timing['all']:.1f} ms" if timing["all"] is not None else "생략"
        print(f"   {n:>7,} | {timing['paged']:>9.1f} ms | {all_text:>10} | {timing['filterMs']:>6.1f} ms | {timing['pagedCards']}")
        rows.append((n, timing))
    ok("1,000개: 9개만 그리면 100ms 안", rows[0][1]["paged"] < 100, f"{rows[0][1]['paged']:.1f} ms")
    ok("100,000개도 9개만 그리면 화면 카드 수는 9개", rows[2][1]["pagedCards"] == 9)
    ok("전체 카드를 그리면 9개만 그릴 때보다 느림 (10,000개)", rows[1][1]["all"] > rows[1][1]["paged"],
       f"{rows[1][1]['all'] / max(rows[1][1]['paged'], 0.1):.0f}배")
    ok("페이지 스크립트 오류 0개", not page.errors, "; ".join(page.errors))
    page.context.close()


def prepare_shot(page):
    """전체 화면 캡처 전: 스크롤 애니메이션 요소를 모두 보이게, 타이핑은 완성된 문장으로"""
    page.evaluate("document.querySelectorAll('.reveal').forEach(el => el.classList.add('is-visible'))")
    page.wait_for_timeout(3800)
    scroll_to(page, 0)
    page.wait_for_timeout(300)


def check_screenshots(browser, base):
    SHOTS.mkdir(parents=True, exist_ok=True)
    title("진짜 GitHub API로 한 번 불러오기 (실패하면 가짜 응답으로 대신)")
    page = new_page(browser, base, mock=False, fonts=True)
    try:
        wait_cards(page, timeout=8000)
        source = "진짜 GitHub API"
    except Exception:
        page.context.close()
        page = new_page(browser, base)
        wait_cards(page)
        source = "가짜 응답 (API에 닿지 못함)"
    ok(f"Projects 데이터: {source}", card_count(page) > 0, f"카드 {card_count(page)}개")
    repos = page.evaluate("store.getState().projects.items")
    page.context.close()

    def shot(name, viewport=DESKTOP, scheme="light", full=True, before=None, **mock_args):
        page = new_page(browser, base, viewport=viewport, scheme=scheme, fonts=True, **({"body": repos} | mock_args))
        if before:
            before(page)
        else:
            wait_cards(page)
            prepare_shot(page)
        path = SHOTS / f"{name}.png"
        page.screenshot(path=str(path), full_page=full)
        ok(f"{path.relative_to(ROOT)}", path.stat().st_size > 10_000, f"{path.stat().st_size // 1024} KB")
        if full:  # README 비교표용: 첫 화면(창 크기)만 따로 저장 → 표가 너무 길어지지 않게
            top = SHOTS / f"{name}-top.png"
            page.screenshot(path=str(top), full_page=False)
            ok(f"{top.relative_to(ROOT)} (첫 화면만)", top.stat().st_size > 5_000, f"{top.stat().st_size // 1024} KB")
        page.context.close()

    title("자동 캡처 → docs/screenshots/auto/")
    shot("desktop")
    shot("desktop-dark", scheme="dark")
    shot("tablet", viewport={"width": 768, "height": 1024})
    shot("mobile", viewport=MOBILE)
    shot("mobile-dark", viewport=MOBILE, scheme="dark")

    def open_menu(page):
        wait_cards(page)
        page.wait_for_timeout(3800)
        page.click("#hamburger")
        page.wait_for_timeout(400)

    shot("mobile-menu", viewport=MOBILE, full=False, before=open_menu)

    def go_projects(page):
        page.evaluate("document.querySelector('#projects').scrollIntoView({behavior: 'instant'})")
        page.wait_for_timeout(400)

    shot("state-loading", full=False, hold=True, before=go_projects)
    shot("state-error", full=False, status=403, body={"message": "rate limit"},
         headers={"x-ratelimit-reset": str(int(time.time()) + 1800)},
         before=lambda p: (p.wait_for_selector(".state--error"), go_projects(p)))
    shot("state-empty", full=False, body=[], before=lambda p: (p.wait_for_selector(".state--empty"), go_projects(p)))

    def form_errors(page):
        page.evaluate("document.querySelector('#contact').scrollIntoView({behavior: 'instant'})")
        page.wait_for_timeout(900)
        page.fill("#email", "hong@example")
        page.click(".form__submit")
        page.wait_for_timeout(300)

    shot("form-errors", full=False, before=form_errors)


def check_deploy(browser, base):
    title(f"배포 주소에서 확인: {base}")
    page = new_page(browser, base, mock=False)
    ok("페이지 열림 + 제목", "포트폴리오" in page.title(), page.title())
    ok("섹션 5개 + footer", page.locator("main section").count() == 5 and page.locator("footer").count() == 1)
    css_ok = page.evaluate("getComputedStyle(document.querySelector('.nav')).display") == "flex"
    ok("CSS 적용됨 (nav가 flex)", css_ok)
    try:
        page.wait_for_selector(".project-card, .state--error, .state--empty", timeout=10000)
    except Exception:
        pass
    if card_count(page) > 0:
        ok("GitHub API → 카드 표시 (진짜 데이터)", True, f"{card_count(page)}개: " + ", ".join(
            page.eval_on_selector_all(".project-card__title a", "els => els.slice(0, 5).map(e => e.textContent)")))
    else:
        ok("GitHub API 응답 → 에러/빈 상태 UI 표시", page.locator(".state--error, .state--empty").count() > 0,
           page.text_content("#projects-status").strip())
    page.click("#theme-toggle")
    page.reload()
    ok("다크 모드 → 새로고침 후 유지", page.get_attribute("html", "data-theme") == "dark")
    scroll_to(page, 400)
    ok("스크롤 400px → 네비 배경 + 맨 위로 버튼", has_class(page, ".header", "is-scrolled") and has_class(page, "#scroll-top", "is-visible"))
    page.evaluate("document.querySelector('#contact').scrollIntoView({behavior: 'instant'})")
    page.click(".form__submit")
    ok("폼 빈 칸 제출 → 에러 문구 3개", all(page.text_content(f"#{f}-error") for f in ["name", "email", "message"]))
    ok("페이지 스크립트 오류 0개", not page.errors, "; ".join(page.errors))
    page.context.close()
    page = new_page(browser, base, viewport=MOBILE, mock=False)
    page.click("#hamburger")
    page.wait_for_timeout(400)
    ok("모바일: 햄버거 → 메뉴 열림", has_class(page, "#nav-menu", "active"))
    page.context.close()


GROUPS = {"unit": check_unit, "responsive": check_responsive, "interaction": check_interaction,
          "form": check_form, "api": check_api, "state": check_state, "bonus": check_bonus,
          "scale": check_scale, "screenshots": check_screenshots, "deploy": check_deploy}


def main():
    args = sys.argv[1:]
    if not args or args[0] not in GROUPS:
        print("사용법: python tests/e2e.py [" + "|".join(GROUPS) + "] [--url 주소]")
        sys.exit(2)
    group = args[0]
    url = args[args.index("--url") + 1] if "--url" in args else None
    server = None
    if url is None:
        server, url = start_server()
    url = url if url.endswith("/") else url + "/"
    channel = os.environ.get("BROWSER_CHANNEL") or None  # 보통은 비움 (playwright가 받은 Chromium 사용)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel=channel)
        print(f"브라우저: {'Chrome' if channel else 'Chromium'} {browser.version}, 주소: {url}")
        GROUPS[group](browser, url)
        browser.close()
    if server:
        server.shutdown()
    print(f"\n[결과] {sum(results)}/{len(results)} 통과")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
