from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A phone stands in its dock receiving signal waves from a small antenna mast, its screen showing a download arrow over a half-filled progress bar.'


def draw(s):
    slab(s, -10, -14, 0, 74, 30, 10, 6)
    f = lean(s, 0, 0, 8, 12)
    sc, (w, h) = phone(s, f, 54, 104, 4)
    sc.glyph("down", w/2, h/2 + 10, 12, BOLD)
    sc.rect(6, 24, w - 12, 6, 3, EDGE)
    sc.raised(rr((w - 12)*.55, 6, 3, 6, 24), 1, BOLD)
    sc.rules(10, 14, [24], 4)
    slab(s, 96, -40, 0, 20, 20, 3, 3)
    for dx in (-6, 6):
        s.line([(106 + dx, -30, 3), (106, -30, 80)], EDGE)
    for z in (24, 46, 66):
        k = (80 - z)/77*6
        s.line([(106 - k, -30, z), (106 + k, -30, z)], DETAIL)
    s.ellipse(106, -30, 82, 2, 2, BOLD)
    mast = front(s, 106, -30, 82)
    for r in (8, 14, 20):
        mast.line([(r*cos(radians(a)), r*sin(radians(a))) for a in range(150, 211, 6)], DETAIL)
        mast.line([(r*cos(radians(a)), r*sin(radians(a))) for a in range(-30, 31, 6)], DETAIL)
