"""static_check.py — 브라우저 없이 파일 내용만 읽어서 요구사항을 확인한다.

사용법: python3 tests/static_check.py <그룹>
그룹: structure, html, css, js, es6
결과: 항목마다 ✅/❌ 한 줄, 하나라도 ❌면 종료 코드 1
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
CSS = (ROOT / "css" / "style.css").read_text(encoding="utf-8")
JS_FILES = sorted((ROOT / "js").glob("*.js"))
JS = {p.name: p.read_text(encoding="utf-8") for p in JS_FILES}
JS_ALL = "\n".join(JS.values())

results = []


def ok(desc, cond, detail=""):
    results.append(bool(cond))
    mark = "✅" if cond else "❌"
    print(f"{mark} {desc}" + (f"  ({detail})" if detail else ""))


def strip_comments(code):
    """// 주석과 /* */ 주석을 지운다 (주석 속 단어로 잘못 판단하지 않게)"""
    code = re.sub(r"/\*.*?\*/", "", code, flags=re.S)
    return re.sub(r"(^|[^:'\"`])//.*", r"\1", code)


class Collector(HTMLParser):
    """HTML 태그를 모두 모은다: [(태그, {속성})]"""

    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    handle_startendtag = handle_starttag


parser = Collector()
parser.feed(HTML)
TAGS = parser.tags


def tags(name):
    return [a for t, a in TAGS if t == name]


# ---------------------------------------------------------------- 1. 구조
def check_structure():
    for path in ["index.html", "css", "js", "images"]:
        ok(f"{path} 있음", (ROOT / path).exists())
    ok("css/style.css 있음", (ROOT / "css/style.css").is_file())
    ok("js/ 안 파일", len(JS_FILES) >= 1, ", ".join(JS))
    ok("images/ 안 파일", any((ROOT / "images").iterdir()),
       ", ".join(p.name for p in sorted((ROOT / "images").iterdir())))
    css_links = [a.get("href") for a in tags("link") if a.get("rel") == "stylesheet"]
    ok("외부 스타일시트 연결 <link href=\"css/style.css\">", "css/style.css" in css_links)
    scripts = [a.get("src") for a in tags("script") if a.get("src")]
    missing = [s for s in scripts if not (ROOT / s).is_file()]
    ok("HTML이 부르는 JS 파일이 모두 존재", scripts and not missing, f"{len(scripts)}개" + (f", 없음: {missing}" if missing else ""))
    not_called = [n for n in JS if f"js/{n}" not in scripts]
    ok("js/ 안 파일을 모두 HTML에 연결", not not_called, "빠진 파일: " + ", ".join(not_called) if not_called else "")
    ok("Live Server 설정 (.vscode)", (ROOT / ".vscode/extensions.json").is_file())
    ok("앱 시작점 js/app.js 있음", "app.js" in JS)
    ok("app.js를 맨 마지막에 부름 (다른 파일이 모두 준비된 뒤)", scripts and scripts[-1] == "js/app.js", scripts[-1] if scripts else "")
    defined = sorted(set(re.findall(r"^const (init\w+) = \(\) =>", JS_ALL, re.M)))
    called = set(re.findall(r"(init\w+)\(\);", JS.get("app.js", "")))
    ok("기능 파일의 init 함수를 app.js가 모두 호출", defined and set(defined) <= called, ", ".join(defined))


# ---------------------------------------------------------------- 2. HTML
def check_html():
    for t in ["header", "nav", "main", "section", "article", "footer"]:
        ok(f"<{t}> 사용", tags(t), f"{len(tags(t))}개")
    divs = len(tags("div"))
    semantic = sum(len(tags(t)) for t in ["header", "nav", "main", "section", "article", "footer"])
    ok("div만으로 감싸지 않음 (시맨틱 태그가 있음)", semantic >= 6, f"시맨틱 {semantic}개, div {divs}개")
    section_ids = {a.get("id") for a in tags("section")}
    for sid, label in [("hero", "Hero"), ("about", "About"), ("skills", "Skills"),
                       ("projects", "Projects"), ("contact", "Contact")]:
        ok(f"{label} 섹션 (#{sid})", sid in section_ids)
    ok("Footer", tags("footer"))
    hero = HTML.split('id="hero"')[1].split("</section>")[0]
    ok("Hero: 인사말 + CTA 버튼 2개", "Hello" in hero and hero.count('class="btn') >= 2)
    ok("About: 프로필 이미지", 'about__photo' in HTML)
    footer = HTML.split("<footer")[1]
    ok("Footer: 저작권(©) + 소셜 링크", "&copy;" in footer and "github.com" in footer)
    nav = HTML.split("<nav")[1].split("</nav>")[0]
    anchors = re.findall(r'href="#(\w+)"', nav)
    ok("네비게이션 앵커 링크가 실제 섹션을 가리킴",
       anchors and all(a in section_ids for a in anchors), " ".join("#" + a for a in anchors))
    imgs = tags("img")
    bad = [a.get("src") for a in imgs if len((a.get("alt") or "").strip()) < 5]
    ok("모든 <img>에 의미 있는 alt", imgs and not bad,
       f"{len(imgs)}개: " + " / ".join(a.get("alt", "") for a in imgs))
    labels = {a.get("for") for a in tags("label")}
    fields = [a.get("id") for t, a in TAGS if t in ("input", "textarea", "select")]
    ok("폼 <label for>와 입력칸 id가 모두 짝", fields and set(fields) <= labels,
       ", ".join(f"{f}↔{f}" for f in fields))
    ok("inline style 없음 (style=\"...\")", 'style="' not in HTML)
    ok("onclick 속성 없음", "onclick" not in HTML.lower())


# ---------------------------------------------------------------- 3. CSS
def check_css():
    root = re.search(r":root\s*{(.*?)}", CSS, re.S).group(1)
    for kind, pattern in [("색", r"--color-"), ("글꼴", r"--font-|--fs-"), ("간격", r"--space-")]:
        ok(f":root 변수 - {kind}", re.search(pattern, root), f"{len(re.findall(pattern, root))}개")
    dark = re.search(r'\[data-theme="dark"\]\s*{(.*?)}', CSS, re.S)
    ok('다크 모드 변수 [data-theme="dark"]', dark, f"{len(re.findall('--', dark.group(1)))}개 덮어씀" if dark else "")
    nav = re.search(r"\.nav\s*{(.*?)}", CSS, re.S).group(1)
    ok("네비게이션 Flexbox (display:flex + space-between)", "display: flex" in nav and "space-between" in nav)
    ok("Projects Grid auto-fit + minmax",
       re.search(r"\.projects__grid\s*{[^}]*display: grid[^}]*repeat\(auto-fit, minmax\(", CSS))
    queries = re.findall(r"@media \((min-width: \d+px)\)", CSS)
    ok("모바일 퍼스트 (min-width 미디어 쿼리만 사용)", queries and "@media (max-width" not in CSS, ", ".join(queries))
    ok("브레이크포인트 768px (태블릿)", "min-width: 768px" in CSS)
    ok("브레이크포인트 1024px (데스크톱)", "min-width: 1024px" in CSS)
    ok("모바일: 햄버거 보임, 768px 이상에서 숨김",
       re.search(r"min-width: 768px.*?\.hamburger\s*{\s*display: none", CSS, re.S))
    ok("모바일 메뉴는 .active일 때만 보임", ".nav__menu.active" in CSS)
    for target in [".btn", ".project-card", ".skill-card"]:
        ok(f"{target}:hover + transition",
           f"{target}:hover" in CSS and re.search(re.escape(target) + r"\s*{[^}]*transition", CSS))
    ok("카드 box-shadow", re.search(r"\.project-card\s*{[^}]*box-shadow", CSS))
    ok("외부 CSS 라이브러리 없음 (Bootstrap, Tailwind)",
       not re.search(r"bootstrap|tailwind", HTML + CSS, re.I))


# ---------------------------------------------------------------- 4. JS 기초
def check_js():
    scripts = [a for a in tags("script") if a.get("src")]
    ok("모든 <script>에 defer", scripts and all("defer" in a for a in scripts), f"{len(scripts)}개")
    code = strip_comments(JS_ALL)
    n_const = len(re.findall(r"\bconst ", code))
    n_let = len(re.findall(r"\blet ", code))
    ok("var 사용 0번", not re.search(r"\bvar\s", code), f"const {n_const}번, let {n_let}번")
    ok("onclick 사용 0번 (HTML, JS)", "onclick" not in (HTML + code).lower())
    ok("addEventListener 사용", "addEventListener" in code, f"{code.count('addEventListener')}번")
    for api in ["querySelector(", "querySelectorAll(", "textContent", "innerHTML",
                "classList.add", "classList.remove", "classList.toggle"]:
        ok(f"{api.rstrip('(')} 사용", api in code, f"{code.count(api)}번")
    for event in ["click", "submit", "scroll", "input"]:
        ok(f"'{event}' 이벤트", re.search(r"addEventListener\(\s*'" + event + "'", code))
    ok("event.preventDefault()", "event.preventDefault()" in code, f"{code.count('preventDefault()')}번")
    ok("JS에서 element.style 직접 수정 없음 (클래스로만)", not re.search(r"\.style\.", code))
    sources = " ".join((a.get("src") or "") + (a.get("href") or "") for t, a in TAGS if t in ("script", "link"))
    ok("외부 JS 라이브러리 없음 (React, Vue, jQuery)",
       not re.search(r"react|vue|jquery|angular", sources, re.I) and not re.search(r"\bReact\.|\bVue\.|\$\(|jQuery\(", code),
       "불러오는 외부 파일: Google Fonts만")


# ---------------------------------------------------------------- 7. ES6+
def check_es6():
    code = strip_comments(JS_ALL)
    ok("화살표 함수 =>", "=>" in code, f"{code.count('=>')}번")
    ok("템플릿 리터럴 `...${}`", "${" in code, f"{code.count('${')}번")
    destructuring = re.findall(r"\(\{\s*[\w, :=']+\}\)\s*=>|const\s*\{[^}]+\}\s*=", code)
    ok("구조분해 할당 { a, b }", destructuring, f"{len(destructuring)}곳")
    for method, where in [(".map(", "GitHub 데이터 → 카드 HTML"), (".filter(", "언어 필터, 포크 제외"),
                          (".forEach(", "배열 순회")]:
        ok(f"{method.strip('.(')} 사용 - {where}", method in code, f"{code.count(method)}번")
    ok("async / await", "async" in code and "await" in code, f"await {code.count('await ')}번")
    ok("fetch 사용", "fetch(" in code)
    ok("try / catch", "try {" in code and "catch" in code, f"try {code.count('try {')}번")
    ok("API 주소 https://api.github.com/users/{아이디}/repos",
       "https://api.github.com/users/${CONFIG.GITHUB_USER}/repos" in code)


GROUPS = {"structure": check_structure, "html": check_html, "css": check_css,
          "js": check_js, "es6": check_es6}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in GROUPS:
        print("사용법: python3 tests/static_check.py [" + "|".join(GROUPS) + "]")
        sys.exit(2)
    GROUPS[sys.argv[1]]()
    print(f"\n[결과] {sum(results)}/{len(results)} 통과")
    sys.exit(0 if all(results) else 1)
