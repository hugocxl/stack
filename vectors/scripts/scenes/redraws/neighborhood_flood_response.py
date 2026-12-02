from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Floodwater stands around a house up to its door sill, a row of sandbags lining its front wall under a warning triangle.'


def draw(s):
    from scenes.redraws._sf import house
    house(s, 0, 0, 0, 70, 52, 38, 26)
    f = front(s, 0, 52, 0)
    f.rect(10, 0, 14, 26, 0, EDGE)
    f.rect(32, 12, 26, 14, 0, DETAIL)
    sd = side(s, 70, 52, 0)
    sd.rect(14, 14, 12, 12, 0, DETAIL)
    sd.rect(30, 14, 12, 12, 0, DETAIL)
    for i in range(6):
        x = -2 + i*13
        slab(s, x, 56, 8, 12, 8, 7, 3.8)
    s.face([(-24, -22, 9), (110, -22, 9), (110, 96, 9), (-24, 96, 9)], EDGE) if False else None
    w = top(s, -26, 100, 9)
    w.loop([(0, 0), (140, 0), (140, 128), (0, 128)], EDGE) if False else None
    for k, (x, y, r) in enumerate(((10, 18, 12), (82, 10, 16), (110, 60, 10), (60, 4, 8))):
        w.line([(x + r*cos(radians(a)), y + r*.6*sin(radians(a))) for a in range(200, 341, 10)], DETAIL)
    w.line([(0, 40), (24, 40)], GUIDE)
    w.line([(10, 120), (30, 120)], GUIDE)
    s.line([(-26, 100, 9), (-26, -24, 9), (114, -24, 9)], GUIDE)
    s.line([(-26, 100, 9), (114, 100, 9), (114, -24, 9)], EDGE)
    s.line([(0, 52, 9), (70, 52, 9), (70, 0, 9)], BOLD)
    warning(s, 90, 76, 48, 22)
