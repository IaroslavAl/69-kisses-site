#!/usr/bin/env python3
"""Builds the static support site from the texts below.

Run from the repository root:  python3 tools/build.py
Edit texts here (or the privacy fragments in tools/content), then rebuild and
commit the generated HTML. No dependencies beyond the Python standard library.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://iaroslaval.github.io"
BASE = "/69-kisses-site/"  # path of the site on the host
EMAIL = "beldin_dev@icloud.com"
UPDATED = "2026-11-28"
LANGS = ["en", "ru"]
ASSET_VERSION = "1"


def asset(name: str) -> str:
    return f"{BASE}assets/{name}"


# ---------------------------------------------------------------------------
# Texts
# ---------------------------------------------------------------------------

T: dict[str, dict] = {
    "en": {
        "locale": "en_US",
        "lang_name": "English",
        "name": "69 Kisses",
        "title": "69 Kisses — spicy card game for couples · Support",
        "description": (
            "Support for 69 Kisses, a card game for adult couples on iPhone: "
            "contact the developer and get answers about purchases, Face ID and "
            "anonymous statistics."
        ),
        "og_title": "69 Kisses — spicy card game for couples",
        "skip": "Skip to content",
        "nav": [("#how", "How it works"), ("#faq", "FAQ"), ("#support", "Support")],
        "lang_label": "Language",
        "eyebrow": "Card game for couples · iPhone · 18+",
        "h1": "69 Kisses",
        "lead": (
            "69 cards, three levels from flirting to passion, and a kiss on every "
            "card you play. For any couple: him & her, him & him, her & her."
        ),
        "facts": ["21 cards free", "No account", "No ads"],
        "how_kicker": "How it works",
        "how_h2": "A card, a task, a kiss",
        "how_lead": "The deck holds 69 cards, 23 on each of three levels: Flirt, Foreplay and Sex.",
        "steps": [
            ("Tap the deck", "A card flips over with a task for the two of you."),
            ("Play at your pace", "Some tasks come with a timer, so nobody has to watch the clock."),
            ("Skip any card", "Not in the mood for a card? Swipe it away and take the next one."),
            ("Collect kisses", "Every card you play gets a kiss and joins your collection."),
        ],
        "features_kicker": "Made for your couple",
        "features_h2": "Private by design",
        "features_lead": "No sign-up, nothing tied to you, and only text on the cards.",
        "features": [
            ("Any couple", "Him & her, him & him, her & her: every task is written for your pair."),
            ("Props at hand", "Tell the game what you have, like a blindfold or a scarf, and tasks that need something else won’t come up."),
            ("No account", "Open the app and play. Your game stays on your device."),
            ("Face ID lock", "Lock the app with Face ID. The check happens on your iPhone."),
            ("Text only", "Cards are text only: no photos, no videos."),
            ("Free to start", "21 cards, the first 7 of each level, are free. The full deck is a one-time purchase with no subscription."),
        ],
        "faq_kicker": "FAQ",
        "faq_h2": "Questions about the app",
        "faq": [
            ("How do I restore my purchase?", [
                "If you bought the full deck before, for example on another iPhone or before reinstalling the app, open <strong>Settings → Restore purchases</strong>. The same button is on the full deck screen.",
                "Make sure you are signed in to the App Store with the Apple Account you used for the purchase and that you are online. If the deck still doesn’t unlock, email me. Refunds are handled by Apple at <a href=\"https://reportaproblem.apple.com\">reportaproblem.apple.com</a>.",
            ]),
            ("How does the Face ID lock work?", [
                "Turn it on in <strong>Settings → Lock with Face ID</strong>. The app then asks for Face ID when it opens and when you return to it. If Face ID doesn’t recognize you, you can enter your iPhone passcode instead.",
                "If the switch doesn’t turn on, check that Face ID or a passcode is set up in the iPhone’s <strong>Settings → Face ID &amp; Passcode</strong> and that 69 Kisses is allowed under <strong>Other Apps</strong> there. Your Face ID data never leaves your iPhone and is not available to the app.",
            ]),
            ("How do I turn off statistics?", [
                "Open <strong>Settings → Anonymous statistics</strong> in the app and turn the switch off. The app stops sending usage events and crash reports right away. Statistics are anonymous: no account, no advertising identifier, nothing tied to you.",
            ]),
            ("Why did my progress reset?", [
                "That’s by design: every launch starts a fresh game, and your progress is kept only on your device for the current session.",
            ]),
            ("Is the app free?", [
                "21 cards, the first 7 of each level, are free. The full deck of 69 cards is a one-time purchase through Apple, with no subscription.",
            ]),
            ("Who is the app for?", [
                "69 Kisses is for adults 18+. Every card is an invitation, not an order: play only what you both want.",
            ]),
            ("What data does the app collect?", [
                "The app uses Firebase and AppMetrica for anonymous usage statistics and crash reports. Events never include card texts. Details are in the <a href=\"{privacy}\">privacy policy</a>.",
            ]),
        ],
        "support_kicker": "Support",
        "support_h2": "Contact the developer",
        "support_text": "Questions, bugs or ideas: write to me directly. To help me reproduce a problem, include the app version from the bottom of the app’s Settings, your iPhone model and iOS version.",
        "support_button": "Email the developer",
        "privacy": "Privacy policy",
        "footer_disclaimer": "For adults 18+. Every card is an invitation, not an order: play only what you both want.",
        "trademarks": "Apple, iPhone and Face ID are trademarks of Apple Inc., registered in the U.S. and other countries and regions. App Store is a service mark of Apple Inc.",
        "back": "Back to the app page",
        "privacy_title": "Privacy policy · 69 Kisses",
        "privacy_description": "How 69 Kisses and this website handle data: usage statistics, crash reports, purchases, Face ID, email support and your choices.",
        "notfound_title": "Page not found",
        "notfound_text": "This page does not exist.",
        "jsonld_desc": "Card game for adult couples: 69 cards on three levels, a kiss on every card you play.",
    },
    "ru": {
        "locale": "ru_RU",
        "lang_name": "Русский",
        "name": "69 поцелуев",
        "title": "69 поцелуев — пикантная игра для пар · Поддержка",
        "description": (
            "Поддержка «69 поцелуев», карточной игры для взрослых пар на iPhone: "
            "связь с разработчиком и ответы о покупках, Face ID и анонимной "
            "статистике."
        ),
        "og_title": "69 поцелуев — пикантная игра для пар",
        "skip": "Перейти к содержанию",
        "nav": [("#how", "Как играть"), ("#faq", "Вопросы"), ("#support", "Поддержка")],
        "lang_label": "Язык",
        "eyebrow": "Карточная игра для пар · iPhone · 18+",
        "h1": "69 поцелуев",
        "lead": (
            "69 карт, три уровня — от флирта до страсти — и поцелуй на каждой "
            "сыгранной карте. Для любой пары: он и она, он и он, она и она."
        ),
        "facts": ["21 карта бесплатно", "Без регистрации", "Без рекламы"],
        "how_kicker": "Как играть",
        "how_h2": "Карта, задание, поцелуй",
        "how_lead": "В колоде 69 карт, по 23 на каждом из трёх уровней: «Флирт», «Прелюдия» и «Секс».",
        "steps": [
            ("Коснитесь колоды", "Карта перевернётся и покажет задание для вас двоих."),
            ("Играйте в своём темпе", "У некоторых заданий есть таймер, так что следить за часами не придётся."),
            ("Пропускайте любую карту", "Карта не по настроению? Смахните её и возьмите следующую."),
            ("Собирайте поцелуи", "Каждая сыгранная карта получает поцелуй и попадает в вашу коллекцию."),
        ],
        "features_kicker": "Для вашей пары",
        "features_h2": "Только для вас",
        "features_lead": "Без регистрации, ничего не привязано к вам, на картах только текст.",
        "features": [
            ("Любая пара", "Он и она, он и он, она и она — каждое задание написано под вашу пару."),
            ("Реквизит под рукой", "Отметьте, что есть, например повязку на глаза или шарф, — и задания, для которых чего-то не хватает, не выпадут."),
            ("Без регистрации", "Откройте приложение и играйте. Игра остаётся на вашем устройстве."),
            ("Вход по Face ID", "Закройте приложение входом по Face ID. Проверка проходит на iPhone."),
            ("Только текст", "На картах только текст: никаких фото и видео."),
            ("Бесплатное начало", "21 карта — первые 7 каждого уровня — бесплатно. Полная колода — разовая покупка, без подписки."),
        ],
        "faq_kicker": "Вопросы",
        "faq_h2": "Частые вопросы",
        "faq": [
            ("Как восстановить покупку?", [
                "Если вы уже покупали полную колоду — например, на другом iPhone или до переустановки приложения, — откройте <strong>Настройки → Восстановить покупки</strong>. Такая же кнопка есть на экране полной колоды.",
                "Проверьте, что в App Store выполнен вход в тот же аккаунт Apple, с которого была покупка, и что есть интернет. Если колода так и не открылась, напишите мне. Возвратом денег занимается Apple: <a href=\"https://reportaproblem.apple.com\">reportaproblem.apple.com</a>.",
            ]),
            ("Как работает вход по Face ID?", [
                "Включите его в <strong>Настройки → Вход по Face ID</strong>. После этого приложение спрашивает Face ID при открытии и при возвращении в него. Если Face ID вас не узнал, можно ввести код-пароль iPhone.",
                "Если тумблер не включается, проверьте, что Face ID или код-пароль настроены в настройках iPhone, в разделе <strong>Face ID и код-пароль</strong>, и что приложению «69 поцелуев» там разрешён Face ID в списке <strong>Другие приложения</strong>. Данные Face ID не покидают iPhone и недоступны приложению.",
            ]),
            ("Как выключить статистику?", [
                "Откройте в приложении <strong>Настройки → Анонимная статистика</strong> и выключите тумблер. Приложение сразу перестанет отправлять события и отчёты о сбоях. Статистика анонимна: без аккаунта, без рекламного идентификатора, ничего не привязано к вам.",
            ]),
            ("Почему сбросился прогресс?", [
                "Так задумано: каждый запуск начинает новую игру, а прогресс хранится только на устройстве и только в текущей сессии.",
            ]),
            ("Приложение бесплатное?", [
                "21 карта — первые 7 каждого уровня — бесплатно. Полная колода из 69 карт — разовая покупка через Apple, без подписки.",
            ]),
            ("Для кого приложение?", [
                "«69 поцелуев» — для взрослых 18+. Каждая карта — приглашение, а не приказ: играйте только в то, чего хочется обоим.",
            ]),
            ("Какие данные собирает приложение?", [
                "Приложение использует Firebase и AppMetrica для анонимной статистики использования и отчётов о сбоях. Тексты карт в события не попадают. Подробнее — в <a href=\"{privacy}\">политике конфиденциальности</a>.",
            ]),
        ],
        "support_kicker": "Поддержка",
        "support_h2": "Написать разработчику",
        "support_text": "Вопросы, ошибки и идеи — пишите мне напрямую. Чтобы я мог воспроизвести проблему, укажите версию приложения (она внизу его настроек), модель iPhone и версию iOS.",
        "support_button": "Написать разработчику",
        "privacy": "Политика конфиденциальности",
        "footer_disclaimer": "Для взрослых 18+. Каждая карта — приглашение, а не приказ: играйте только в то, чего хочется обоим.",
        "trademarks": "Apple, iPhone и Face ID — товарные знаки Apple Inc., зарегистрированные в США и других странах и регионах. App Store — знак обслуживания Apple Inc.",
        "back": "Вернуться на страницу приложения",
        "privacy_title": "Политика конфиденциальности · 69 поцелуев",
        "privacy_description": "Как «69 поцелуев» и этот сайт обращаются с данными: статистика использования, отчёты о сбоях, покупки, Face ID, поддержка по почте и ваш выбор.",
        "notfound_title": "Страница не найдена",
        "notfound_text": "Такой страницы нет.",
        "jsonld_desc": "Карточная игра для взрослых пар: 69 карт на трёх уровнях и поцелуй на каждой сыгранной карте.",
    },
}

ICONS = {
    "couple": '<circle cx="8.5" cy="8" r="3"/><circle cx="15.5" cy="8" r="3"/><path d="M3 19c0-3 2.5-5 5.5-5 1.4 0 2.6.4 3.5 1.1.9-.7 2.1-1.1 3.5-1.1 3 0 5.5 2 5.5 5"/>',
    "props": '<path d="M3 12c3-4 6-6 9-6s6 2 9 6c-3 4-6 6-9 6s-6-2-9-6z"/><path d="M4 5l16 14"/>',
    "account": '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c0-3.5 3-6 7-6s7 2.5 7 6"/><path d="M4 4l16 16"/>',
    "lock": '<rect x="5" y="10.5" width="14" height="9.5" rx="2.5"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>',
    "text": '<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M8 8h8M8 12h8M8 16h5"/>',
    "gift": '<rect x="4" y="9" width="16" height="11" rx="2"/><path d="M3 9h18M12 9v11"/><path d="M12 9c-1.5-3-5-4-5-1.5S10 9 12 9zM12 9c1.5-3 5-4 5-1.5S14 9 12 9z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M4 7l8 6 8-6"/>',
}
FEATURE_ICONS = ["couple", "props", "account", "lock", "text", "gift"]


def icon(name: str) -> str:
    return (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def page_url(lang: str, kind: str) -> str:
    return f"{SITE}{BASE}{lang}/" + ("privacy/" if kind == "privacy" else "")


def head(lang: str, kind: str, title: str, description: str, *, noindex: bool = False, canonical: str | None = None) -> str:
    t = T[lang]
    canonical = canonical or page_url(lang, kind)
    alternates = "".join(
        f'\n    <link rel="alternate" hreflang="{l}" href="{page_url(l, kind)}" />' for l in LANGS
    ) + f'\n    <link rel="alternate" hreflang="x-default" href="{page_url("en", kind)}" />'
    og_locales = "".join(
        f'\n    <meta property="og:locale:alternate" content="{T[l]["locale"]}" />' for l in LANGS if l != lang
    )
    robots = '\n    <meta name="robots" content="noindex" />' if noindex else ""
    jsonld = ""
    if kind == "home":
        data = {
            "@context": "https://schema.org",
            "@type": "MobileApplication",
            "name": t["name"],
            "description": t["jsonld_desc"],
            "operatingSystem": "iOS",
            "applicationCategory": "EntertainmentApplication",
            "contentRating": "18+",
            "inLanguage": lang,
            "url": page_url(lang, "home"),
            "image": f"{SITE}{asset('icon-256.png')}",
            "author": {"@type": "Person", "name": "Iaroslav Beldin", "email": f"mailto:{EMAIL}"},
        }
        jsonld = (
            '\n    <script type="application/ld+json">'
            + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            + "</script>"
        )
    return f"""<!doctype html>
<html lang="{lang}">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}" />{robots}
    <link rel="canonical" href="{canonical}" />{alternates}
    <meta name="theme-color" content="#c23d61" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="{esc(t['name'])}" />
    <meta property="og:title" content="{esc(t['og_title'] if kind == 'home' else title)}" />
    <meta property="og:description" content="{esc(description)}" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:image" content="{SITE}{asset('icon-256.png')}" />
    <meta property="og:locale" content="{t['locale']}" />{og_locales}
    <meta name="twitter:card" content="summary" />
    <link rel="icon" type="image/png" sizes="64x64" href="{asset('icon-64.png')}" />
    <link rel="apple-touch-icon" href="{asset('icon.png')}" />
    <link rel="stylesheet" href="{asset('site.css')}?v={ASSET_VERSION}" />{jsonld}
  </head>
"""


def header(lang: str, kind: str) -> str:
    t = T[lang]
    nav = ""
    if kind == "home":
        nav = '<nav class="site-nav" aria-label="{}">{}</nav>'.format(
            esc(t["name"]), "".join(f'<a href="{h}">{esc(label)}</a>' for h, label in t["nav"])
        )
    links = "".join(
        f'<a href="{BASE}{l}/' + ("privacy/" if kind == "privacy" else "") + f'" lang="{l}" hreflang="{l}" '
        f'title="{T[l]["lang_name"]}"' + (' aria-current="page"' if l == lang else "") + f">{l.upper()}</a>"
        for l in LANGS
    )
    return f"""  <body>
    <a class="skip" href="#main">{esc(t['skip'])}</a>
    <header class="site-header">
      <div class="wrap">
        <a class="brand" href="{BASE}{lang}/"><img src="{asset('icon-64.png')}" alt="" width="32" height="32" />{esc(t['name'])}</a>
        {nav}
        <div class="lang" role="group" aria-label="{esc(t['lang_label'])}">{links}</div>
      </div>
    </header>
"""


def footer(lang: str) -> str:
    t = T[lang]
    langs = "".join(
        f'<li><a href="{BASE}{l}/" lang="{l}" hreflang="{l}">{T[l]["lang_name"]}</a></li>' for l in LANGS if l != lang
    )
    return f"""    <footer class="site-footer">
      <div class="wrap">
        <div class="footer-grid">
          <div>
            <div class="footer-brand"><img src="{asset('icon-64.png')}" alt="" width="28" height="28" loading="lazy" />{esc(t['name'])}</div>
            <p>{esc(t['footer_disclaimer'])}</p>
          </div>
          <ul class="footer-links">
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><a href="{BASE}{lang}/privacy/">{esc(t['privacy'])}</a></li>
            {langs}
          </ul>
        </div>
        <div class="fineprint">
          <p>© 2026 Iaroslav Beldin</p>
          <p>{esc(t['trademarks'])}</p>
        </div>
      </div>
    </footer>
  </body>
</html>
"""


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------


def home(lang: str, canonical: str | None = None) -> str:
    t = T[lang]
    privacy = f"{BASE}{lang}/privacy/"
    steps = "".join(f"<li><h3>{esc(a)}</h3><p>{esc(b)}</p></li>" for a, b in t["steps"])
    features = "".join(
        f'<li class="card"><span class="card-icon">{icon(FEATURE_ICONS[i])}</span><h3>{esc(a)}</h3><p>{esc(b)}</p></li>'
        for i, (a, b) in enumerate(t["features"])
    )
    faq = "".join(
        f"<details{' open' if i == 0 else ''}><summary>{esc(q)}</summary><div>"
        + "".join(f"<p>{p.format(privacy=privacy)}</p>" for p in answers)
        + "</div></details>"
        for i, (q, answers) in enumerate(t["faq"])
    )

    body = f"""    <main id="main">
      <section class="hero">
        <div class="wrap hero-grid">
          <div class="hero-copy">
            <img class="hero-icon" src="{asset('icon-256.png')}" alt="" width="72" height="72" />
            <p class="eyebrow">{esc(t['eyebrow'])}</p>
            <h1>{esc(t['h1'])}</h1>
            <p class="lead">{esc(t['lead'])}</p>
            <div class="cta">
              <ul class="facts">{''.join(f'<li>{esc(f)}</li>' for f in t['facts'])}</ul>
            </div>
          </div>
        </div>
      </section>

      <section class="section" id="how" aria-labelledby="how-title">
        <div class="wrap">
          <div class="section-head">
            <p class="kicker">{esc(t['how_kicker'])}</p>
            <h2 id="how-title">{esc(t['how_h2'])}</h2>
            <p>{esc(t['how_lead'])}</p>
          </div>
          <ol class="steps">{steps}</ol>
        </div>
      </section>

      <section class="section section-alt" id="features" aria-labelledby="features-title">
        <div class="wrap">
          <div class="section-head">
            <p class="kicker">{esc(t['features_kicker'])}</p>
            <h2 id="features-title">{esc(t['features_h2'])}</h2>
            <p>{esc(t['features_lead'])}</p>
          </div>
          <ul class="cards cards-3">{features}</ul>
        </div>
      </section>

      <section class="section" id="faq" aria-labelledby="faq-title">
        <div class="wrap">
          <div class="section-head">
            <p class="kicker">{esc(t['faq_kicker'])}</p>
            <h2 id="faq-title">{esc(t['faq_h2'])}</h2>
          </div>
          <div class="faq">{faq}</div>
        </div>
      </section>

      <section class="section section-alt" id="support" aria-labelledby="support-title">
        <div class="wrap">
          <div class="support">
            <div>
              <p class="kicker">{esc(t['support_kicker'])}</p>
              <h2 id="support-title">{esc(t['support_h2'])}</h2>
              <p>{esc(t['support_text'])}</p>
            </div>
            <div class="support-actions">
              <a class="button" href="mailto:{EMAIL}">{icon('mail')}{esc(t['support_button'])}</a>
              <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
              <a href="{privacy}">{esc(t['privacy'])}</a>
            </div>
          </div>
        </div>
      </section>
    </main>
"""
    return head(lang, "home", t["title"], t["description"], canonical=canonical) + header(lang, "home") + body + footer(lang)


def privacy_page(lang: str) -> str:
    t = T[lang]
    fragment = (ROOT / "tools" / "content" / f"privacy-{lang}.html").read_text()
    body = f"""    <main id="main" class="wrap">
      <article class="policy">
        <a class="back" href="{BASE}{lang}/">← {esc(t['back'])}</a>
        {fragment.strip()}
      </article>
    </main>
"""
    return head(lang, "privacy", t["privacy_title"], t["privacy_description"]) + header(lang, "privacy") + body + footer(lang)


def not_found() -> str:
    t = T["en"]
    items = "".join(
        f'<p lang="{l}"><strong>{esc(T[l]["notfound_title"])}.</strong> {esc(T[l]["notfound_text"])} '
        f'<a href="{BASE}{l}/">{esc(T[l]["back"])}</a> · <a href="{BASE}{l}/privacy/">{esc(T[l]["privacy"])}</a></p>'
        for l in LANGS
    )
    body = f"""    <main id="main" class="wrap">
      <div class="notfound">
        <h1>404</h1>
        {items}
      </div>
    </main>
"""
    return head("en", "404", "Page not found · 69 Kisses", t["description"], noindex=True) + header("en", "404") + body + footer("en")


def sitemap() -> str:
    urls = []
    for kind in ("home", "privacy"):
        for lang in LANGS:
            alts = "".join(
                f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{page_url(l, kind)}" />' for l in LANGS
            ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{page_url("en", kind)}" />'
            urls.append(
                f"  <url>\n    <loc>{page_url(lang, kind)}</loc>\n    <lastmod>{UPDATED}</lastmod>{alts}\n  </url>"
            )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )


def write(path: str, text: str) -> None:
    text = text.replace("App Store", "App Store")
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)
    print("wrote", path)


def main() -> None:
    for lang in LANGS:
        write(f"{lang}/index.html", home(lang))
        write(f"{lang}/privacy/index.html", privacy_page(lang))
    write("index.html", home("en", canonical=page_url("en", "home")))
    write("404.html", not_found())
    write("sitemap.xml", sitemap())


if __name__ == "__main__":
    main()
