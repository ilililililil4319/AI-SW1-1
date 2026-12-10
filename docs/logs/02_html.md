# 2. HTML 구조 (시맨틱 마크업)

- 실행 시각: 2026-12-10 17:51:52 KST
- 스크립트: `scripts/02_html.sh`


## 큰 뼈대 태그 (줄 번호)

```text
$ grep -n -E '<(header|nav|main|section|article|footer)[ >]' index.html
30:  <header class="header" id="top">
31:    <nav class="nav container" aria-label="주 메뉴">
54:  <main id="main">
55:    <section class="hero" id="hero" aria-labelledby="hero-title">
72:    <section class="section about" id="about" aria-labelledby="about-title">
95:    <section class="section skills" id="skills" aria-labelledby="skills-title">
99:          <article class="skill-card">
107:          <article class="skill-card">
114:          <article class="skill-card">
126:    <section class="section projects" id="projects" aria-labelledby="projects-title">
137:    <section class="section contact" id="contact" aria-labelledby="contact-title">
165:  <footer class="footer">
```


## 네비게이션 앵커 링크

```text
$ grep -n nav__link index.html
35:        <li><a class="nav__link" href="#about">About</a></li>
36:        <li><a class="nav__link" href="#skills">Skills</a></li>
37:        <li><a class="nav__link" href="#projects">Projects</a></li>
38:        <li><a class="nav__link" href="#contact">Contact</a></li>
```


## 이미지 alt, 폼 label for ↔ input id

```text
$ grep -n -E '<img|<label|<input|<textarea' index.html
74:        <img class="about__photo" src="images/profile.jpg" loading="lazy" decoding="async" alt="파란 셔츠를 입고 활짝 웃는 Haha의 프로필 일러스트" width="240" height="240">
144:            <label class="form__label" for="name">이름</label>
145:            <input class="form__input" id="name" name="name" type="text" autocomplete="name" placeholder="홍길동" aria-describedby="name-error">
149:            <label class="form__label" for="email">이메일</label>
150:            <input class="form__input" id="email" name="email" type="email" autocomplete="email" placeholder="you@example.com" aria-describedby="email-error">
154:            <label class="form__label" for="message">메시지</label>
155:            <textarea class="form__input form__textarea" id="message" name="message" rows="5" placeholder="10자 이상 적어 주세요" aria-describedby="message-error"></textarea>
```


## 자동 검사

```text
$ python3 tests/static_check.py html
✅ <header> 사용  (1개)
✅ <nav> 사용  (1개)
✅ <main> 사용  (1개)
✅ <section> 사용  (5개)
✅ <article> 사용  (3개)
✅ <footer> 사용  (1개)
✅ div만으로 감싸지 않음 (시맨틱 태그가 있음)  (시맨틱 12개, div 17개)
✅ Hero 섹션 (#hero)
✅ About 섹션 (#about)
✅ Skills 섹션 (#skills)
✅ Projects 섹션 (#projects)
✅ Contact 섹션 (#contact)
✅ Footer
✅ Hero: 인사말 + CTA 버튼 2개
✅ About: 프로필 이미지
✅ Footer: 저작권(©) + 소셜 링크
✅ 네비게이션 앵커 링크가 실제 섹션을 가리킴  (#hero #about #skills #projects #contact)
✅ 모든 <img>에 의미 있는 alt  (1개: 파란 셔츠를 입고 활짝 웃는 Haha의 프로필 일러스트)
✅ 폼 <label for>와 입력칸 id가 모두 짝  (name↔name, email↔email, message↔message)
✅ inline style 없음 (style="...")
✅ onclick 속성 없음

[결과] 21/21 통과
```


## 결과

- 확인 통과: 21개, 실패: 0개
