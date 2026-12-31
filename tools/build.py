"""Собирает страницы сайта на всех языках. Запускать перед каждой публикацией: python3 tools/build.py

src/template.html  разметка, одна на все языки
src/games.json     статус каждой игры и ссылка на Google Play
src/texts/xx.txt   тексты на языке xx, строка "ключ: текст"
"""
import hashlib, html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://coollabgames.github.io/"
# папка: (код языка, название в списке)
LANGS = {
    "en": ("en", "English"), "et": ("et", "Eesti"), "ru": ("ru", "Русский"), "es": ("es", "Español"),
    "pt": ("pt-BR", "Português"), "de": ("de", "Deutsch"), "fr": ("fr", "Français"), "it": ("it", "Italiano"),
    "pl": ("pl", "Polski"), "tr": ("tr", "Türkçe"), "ja": ("ja", "日本語"), "ko": ("ko", "한국어"),
    "zh": ("zh-Hans", "简体中文"), "ar": ("ar", "العربية"),
}


# Флаги под играми: порядок по английским названиям языков, один на всех страницах
FLAGS = ["ar", "zh", "en", "et", "fr", "de", "it", "ja", "ko", "pl", "pt", "ru", "es", "tr"]


def texts(code):
    lines = (ROOT / f"src/texts/{code}.txt").read_text("utf-8").splitlines()
    # Названия не должны разрываться на две строки
    lines = [re.sub("(Google|Tiny|CoolLab) (Play|Dragons|Games)", "\\1\u00a0\\2", line) for line in lines]
    return dict(line.split(": ", 1) for line in lines if line)


def version(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:8]


def main():
    # Версия в адресе файла: браузер не смешает новую страницу со старыми стилями
    css = ROOT / "assets/site.css"
    css.write_text(re.sub(r"url\(([\w-]+\.woff2)(\?v=\w+)?\)",
                          lambda m: f"url({m[1]}?v={version(css.parent / m[1])})", css.read_text("utf-8")), "utf-8")

    template = (ROOT / "src/template.html").read_text("utf-8")
    games = json.loads((ROOT / "src/games.json").read_text("utf-8"))
    names = json.loads((ROOT / "src/languages.json").read_text("utf-8"))
    path = lambda code: "" if code == "en" else f"{code}/"
    english = texts("en")
    alternates = "\n".join(f'<link rel="alternate" hreflang="{tag}" href="{SITE}{path(c)}">' for c, (tag, _) in LANGS.items())
    alternates += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}">'

    for code, (tag, name) in LANGS.items():
        t = {k: html.escape(v) for k, v in texts(code).items()}
        if t.keys() != english.keys():
            raise SystemExit(f"{code}.txt: не совпадают ключи {sorted(t.keys() ^ english.keys())}")
        root = "" if code == "en" else "../"

        def value(m):
            key, _, arg = m[1].partition(":")
            game = games.get(arg)
            if key == "status":
                return t[game["status"]]
            if key == "badge":
                cls = ' class="out"' if game["status"] == "out" else ""
                return f'<b{cls}>{t[game.get("long", game["status"])]}</b>'
            if key == "store":
                return f'\n        <a class="btn" href="{game["play"]}">{t["play"]}</a>' if game.get("play") else ""
            if key == "flags":
                ready = game["languages"]
                if set(ready) - set(FLAGS):
                    raise SystemExit(f"{arg}: нет флага для {set(ready) - set(FLAGS)}")
                note = "" if len(ready) == len(FLAGS) else f' <span>({t["flags_note"]})</span>'
                items = ""
                for c in FLAGS:
                    label = f'{names[code][c]}: {t["lang_ready" if c in ready else "lang_planned"]}'
                    items += (f'<li><img{"" if c in ready else " class=soon"} src="{root}assets/flags/{c}.svg" '
                              f'width="32" height="24" alt="{label}" title="{label}" loading="lazy"></li>')
                return f'\n      <div class="langs-in"><p>{t["flags"]}{note}</p><ul>{items}</ul></div>'
            return page[key] if key in page else t[key]

        page = {
            "lang": tag, "dir": "rtl" if code == "ar" else "ltr", "url": SITE + path(code), "root": root,
            "alternates": alternates, "name": name,
            "languages": "".join(
                f'<li><a href="{root}{path(c) or ("./" if not root else "")}" lang="{tg}" hreflang="{tg}"'
                f'{" aria-current=page" if c == code else ""}>{n}</a></li>' for c, (tg, n) in LANGS.items()),
        }
        out = re.sub(r"\{\{([\w:-]+)\}\}", value, template)
        out = re.sub(r"(assets/[\w/-]+\.\w+)", lambda m: f"{m[1]}?v={version(ROOT / m[1])}", out)
        target = ROOT / path(code) / "index.html"
        target.parent.mkdir(exist_ok=True)
        target.write_text(out, "utf-8")

    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{SITE}{path(c)}</loc></url>\n" for c in LANGS) + "</urlset>\n", "utf-8")
    print(f"Готово: {len(LANGS)} языков")


main()
