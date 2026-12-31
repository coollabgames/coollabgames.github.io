# coollabgames.github.io

Сайт студии CoolLab Games на GitHub Pages. Главное назначение —
`app-ads.txt` в корне домена: по нему AdMob подтверждает право на
приложение, указанное в карточке Google Play.

- `app-ads.txt` — авторизованный продавец рекламы (AdMob). Не менять
  формат: одна строка, без лишних пробелов.
- `index.html` — визитка студии.
- Политика конфиденциальности живёт отдельно: репозиторий `privacy` → `/privacy/`.
- `.nojekyll` — отключает обработку Jekyll, чтобы файлы отдавались как есть.

## Как держать сайт актуальным

Главная страница: `index.html`, стили и картинки в `assets/`. Сборки нет.

Статус каждой игры меняется в `index.html` в двух местах:

| Игра | Статус сейчас | Панель вверху | Раздел |
|---|---|---|---|
| Tiny Dragons | Out now, September 2026 | `p-dragons` | `#tiny-dragons` |
| Paint with Fire | In testing, coming 2027 | `p-fire` | `#paint-with-fire` |
| Tiny Thieves | In development | `p-thieves` | `#tiny-thieves` |
| Bee Empire | In development for Android | `p-bees` | `#bee-empire` |
| Teacup Express | In concept | `p-teacup` | `#teacup-express` |

Когда игра вышла:

1. Открыть её страницу в Google Play и убедиться, что она загружается.
2. Добавить в её раздел `<a class="btn" href="...">Get it on Google Play</a>`.
3. Обновить фразу под главным заголовком и описания в `<head>` (`description`, `og:description`).
4. Добавить в подвал ссылку на её политику конфиденциальности.

Ссылки на Google Play: игра Tiny Dragons `com.tinydragons.game` (вверху страницы
и в её разделе) и страница разработчика CoolLab Games (блок Follow the work).

`app-ads.txt` и `paint-with-fire/privacy/` не переносить и не переименовывать:
на них ссылаются AdMob и Google Play.

Перед каждой публикацией запустите `python3 tools/stamp.py`: он ставит версию в адреса стилей, шрифтов и картинок. Без этого браузер может показать новую страницу со старыми стилями.
