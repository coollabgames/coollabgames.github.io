"""Ставит версию (хеш содержимого) в адреса файлов сайта, чтобы браузер не смешивал старые и новые.
Запускать перед каждой публикацией: python3 tools/stamp.py"""
import hashlib, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
v = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()[:8]

css = root / "assets/site.css"
css.write_text(re.sub(r"url\(([\w-]+\.woff2)(\?v=\w+)?\)", lambda m: f"url({m[1]}?v={v(css.parent / m[1])})", css.read_text()))
page = root / "index.html"
page.write_text(re.sub(r"(assets/[\w/-]+\.\w+)(\?v=\w+)?", lambda m: f"{m[1]}?v={v(root / m[1])}", page.read_text()))
