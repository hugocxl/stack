from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "A laptop's design editor shows a selected diamond on its canvas beside an attached inspector panel with three fields."


def draw(s):
    sc, (w, h) = laptop(s, 0, 0, 0, 136, 88)
    sc.line([(0, h - 10), (w, h - 10)], DETAIL)
    for i in range(3):
        sc.circle(6 + i*5, h - 5, 1.4, DETAIL)
    sc.grid(6, 6, 72, h - 20, 6, 4, GUIDE)
    dm = sc.raised([(42, 16), (58, 36), (42, 56), (26, 36)], 1.6, BOLD)
    for x, y in ((26, 16), (58, 16), (26, 56), (58, 56)):
        dm.rect(x - 2, y - 2, 4, 4, 0, BOLD)
    dm.rect(26, 16, 32, 40, 0, GUIDE)
    ip = sc.raised(rr(40, h - 18, 2, w - 44, 4), 2)
    for k in range(3):
        ip.line([(w - 40, h - 26 - k*16), (w - 26, h - 26 - k*16)], DETAIL)
        ip.rect(w - 40, h - 36 - k*16, 32, 7, 1.5, EDGE)
    sc.line([(58, 36), (w - 44, h - 30)], GUIDE, dashed=True)
