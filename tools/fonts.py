"""Собирает урезанные шрифты из полных (Google Fonts, лицензия OFL).
Нужен, только когда в японских, корейских или китайских текстах появились новые знаки.
pip install fonttools brotli; python3 tools/fonts.py <папка с полными шрифтами .ttf>"""
import pathlib, sys
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1])
LATIN = [*range(0x20, 0x7F), *range(0xA0, 0x180), 0x2BC, 0x218, 0x219, 0x21A, 0x21B, *range(0x2010, 0x2027), 0x202F, 0x20AC, 0x2212]


def used(code):
    text = (ROOT / f"src/texts/{code}.txt").read_text("utf-8")
    return sorted({ord(c) for c in text if ord(c) > 0x2E7F or c in "·…“”"})


def make(source, target, chars, **axes):
    font = TTFont(next(p for p in SRC.iterdir() if p.name.startswith(source)))
    options = Options(flavor="woff2", layout_features=["*"], notdef_outline=True)
    subsetter = Subsetter(options)
    subsetter.populate(unicodes=chars)
    subsetter.subset(font)
    if axes:
        font = instancer.instantiateVariableFont(font, axes)
    font.flavor = "woff2"
    font.save(ROOT / "assets" / target)
    missing = "".join(chr(c) for c in chars if c not in font.getBestCmap() and c > 0x2E7F)
    print(target, (ROOT / "assets" / target).stat().st_size, "нет знаков: " + missing if missing else "")


make("Fredoka", "fredoka.woff2", LATIN, wdth=100)
make("Figtree", "figtree.woff2", LATIN)
make("Nunito", "nunito.woff2", [*range(0x400, 0x460), 0x490, 0x491, 0x2116])
make("Nunito", "nunito-latin.woff2", LATIN)
make("BalooBhaijaan2", "baloo.woff2", [0x20, *range(0x600, 0x700), *range(0x200C, 0x2010)])
make("MPLUSRounded1c-ExtraBold", "ja-bold.woff2", used("ja"))
make("MPLUSRounded1c-Medium", "ja.woff2", used("ja"))
make("Jua", "ko-bold.woff2", used("ko"))
make("NotoSansKR", "ko.woff2", used("ko"), wght=(400, 700))
make("NotoSansSC", "zh.woff2", used("zh"), wght=(400, 800))
