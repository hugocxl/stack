"""Build system/fonts/*.woff2 from the upstream Google Fonts sources.

The system has three faces, all SIL OFL 1.1:
  - Hedvig Letters Serif (opsz 12–24, one weight): display, titles and the reading lead.
  - Hedvig Letters Sans (one weight): interface and body text.
  - JetBrains Mono (wght 100–800, upright and italic): code, labels, indices and numbers.

Hedvig ships in one weight on purpose: hierarchy comes from serif against sans, size and ink
against muted, never bold. Each font is subset to Latin, punctuation, arrows and the interface
symbols, with every OpenType feature kept.

Usage (fontTools 4.60.1 and brotli):
  python3 -m venv /tmp/ft && /tmp/ft/bin/pip install fonttools==4.60.1 brotli
  B=https://raw.githubusercontent.com/google/fonts/main/ofl
  curl -LO $B/hedvigletterssans/HedvigLettersSans-Regular.ttf
  curl -Lo HedvigLettersSerif.ttf "$B/hedviglettersserif/HedvigLettersSerif%5Bopsz%5D.ttf"
  curl -Lo JetBrainsMono.ttf "$B/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf"
  curl -Lo JetBrainsMono-Italic.ttf "$B/jetbrainsmono/JetBrainsMono-Italic%5Bwght%5D.ttf"
  /tmp/ft/bin/python scripts/build-font.py HedvigLettersSans-Regular.ttf HedvigLettersSerif.ttf \
    JetBrainsMono.ttf JetBrainsMono-Italic.ttf
"""

import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

UNICODES = (
    "U+0000-00FF,U+0100-017F,U+0192,U+0218-021B,U+02BB-02BC,U+02C6-02C7,U+02D8-02DD,"
    "U+0300-0304,U+0306-0308,U+030A-030C,U+0326-0328,U+2000-206F,U+2070-209F,U+20AC,U+20B9,"
    "U+2100-214F,U+2190-21FF,U+2212,U+2215,U+221E,U+2248,U+2260,U+2264-2265,U+2318,U+2325-2326,"
    "U+232B,U+23CE,U+2500-257F,U+2580-259F,U+25A0-25FF,U+2605,U+2665,U+2713,U+2715,U+FEFF,U+FFFD"
)
# Source file stem → (output file, family name the CSS and Swift call it).
TARGETS = {
    "HedvigLettersSans": ("HedvigLettersSans.woff2", "Hedvig Letters Sans"),
    "HedvigLettersSerif": ("HedvigLettersSerif.woff2", "Hedvig Letters Serif"),
    "JetBrainsMono-Italic": ("JetBrainsMono-Italic.woff2", "JetBrains Mono"),
    "JetBrainsMono": ("JetBrainsMono.woff2", "JetBrains Mono"),
}
fonts = Path(__file__).resolve().parent.parent / "system" / "fonts"

for arg in sys.argv[1:]:
    source = Path(arg)
    key = next(k for k in TARGETS if source.stem.replace("-Regular", "").split("[")[0] == k)
    file, family = TARGETS[key]
    font = TTFont(source)
    options = subset.Options()
    options.flavor = "woff2"
    options.layout_features = ["*"]
    options.name_IDs = ["*"]
    options.name_languages = ["*"]
    options.notdef_outline = True
    options.glyph_names = False
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=subset.parse_unicodes(UNICODES))
    subsetter.subset(font)
    for record in list(font["name"].names):
        if record.nameID in (1, 16):
            font["name"].setName(family, record.nameID, record.platformID, record.platEncID, record.langID)
    font.flavor = "woff2"
    target = fonts / file
    font.save(target)
    axes = ", ".join(f"{a.axisTag} {a.minValue:g}–{a.maxValue:g}" for a in font["fvar"].axes) if "fvar" in font else "static"
    print(f"{target.name}: {target.stat().st_size // 1024} KB, {len(font.getGlyphOrder())} glyphs, {axes}")
