"""Build system/fonts/Allo-Variable.woff2 from the upstream Allo variable font.

Allo (https://allo.joshpuckett.me, SIL OFL 1.1) has three axes: weight, optical size and
roundness. The system fixes roundness at 25 (a hint of warmth on an engineered face) and keeps
weight and optical size variable, so no platform has to set a custom axis. The font is subset to
Latin, punctuation, arrows and the interface symbols, with every OpenType feature kept.

Usage (fontTools 4.60.1 and brotli):
  python3 -m venv /tmp/allo && /tmp/allo/bin/pip install fonttools==4.60.1 brotli
  npm pack allo-font@1.1.1 && tar -xzf allo-font-1.1.1.tgz
  /tmp/allo/bin/python scripts/build-font.py package/fonts/webfonts/AlloVariable.woff2
"""

import sys
from io import BytesIO
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROUNDNESS = 25
UNICODES = (
    "U+0000-00FF,U+0100-017F,U+0192,U+0218-021B,U+02BB-02BC,U+02C6-02C7,U+02D8-02DD,"
    "U+0300-0304,U+0306-0308,U+030A-030C,U+0326-0328,U+2000-206F,U+2070-209F,U+20AC,U+20B9,"
    "U+2100-214F,U+2190-21FF,U+2212,U+2215,U+221E,U+2248,U+2260,U+2264-2265,U+2318,U+2325-2326,"
    "U+232B,U+23CE,U+25A0-25FF,U+2605,U+2665,U+2713,U+2715,U+FEFF,U+FFFD"
)

source = Path(sys.argv[1])
target = Path(__file__).resolve().parent.parent / "system" / "fonts" / "Allo-Variable.woff2"

font = instancer.instantiateVariableFont(TTFont(source), {"ROND": ROUNDNESS})
# Reload the instance so the subsetter sees fully decompiled tables.
buffer = BytesIO()
font.save(buffer)
buffer.seek(0)
font = TTFont(buffer)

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

# One family name everywhere: "Allo", as the CSS and the Swift library call it.
names = font["name"]
for record in list(names.names):
    if record.nameID in (1, 16):
        names.setName("Allo", record.nameID, record.platformID, record.platEncID, record.langID)

font.flavor = "woff2"
font.save(target)
axes = ", ".join(f"{a.axisTag} {a.minValue:g}–{a.maxValue:g}" for a in font["fvar"].axes)
print(f"{target.name}: {target.stat().st_size // 1024} KB, {len(font.getGlyphOrder())} glyphs, axes {axes}")
