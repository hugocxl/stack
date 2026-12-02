from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "An hourglass marks a model's error budget: most of the sand has run through, and a bold band rings the level that remains."


def draw(s):
    from scenes.redraws._sf import turned
    s.disk(0, 0, 0, 30, 30, 6)
    for a in (45, 135, 225, 315):
        post(s, 24*cos(radians(a)), 24*sin(radians(a)), 6, 84, 2) if a in (135, 225, 315) else None
    prof = [(1, 0), (20, 0), (21, 6), (19, 20), (12, 34), (3, 42), (3, 44), (12, 52), (19, 66), (21, 80), (20, 86), (1, 86)]
    turned(s, prof, 0, 0, 6, EDGE, steps=4)
    s.ellipse(0, 0, 6 + 14, 19.6, 19.6, DETAIL, -45, 135)
    turned(s, [(1, 0), (19.5, 0), (19, 6), (17, 12), (9, 16), (1, 17)], 0, 0, 7, EDGE, steps=3)
    s.ellipse(0, 0, 6 + 63, 17.4, 17.4, BOLD)
    turned(s, [(.5, 0), (17, 0), (8, 8), (.5, 9)], 0, 0, 63 + 6 - 8 + 8 - 8, EDGE, steps=2)
    s.line([(0, 0, 49), (0, 0, 24)], DETAIL)
    s.disk(0, 0, 92, 30, 30, 6)
    post(s, 24*cos(radians(45)), 24*sin(radians(45)), 6, 86, 2)
