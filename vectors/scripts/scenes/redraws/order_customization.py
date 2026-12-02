from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A T-shirt on a hanger shows a dashed print area on its chest, waiting for a custom design under a plus badge.'


def draw(s):
    from scenes.redraws._sf import shirt
    s.tube([(30, -1, 70), (30, -1, 77), (33, -1, 81), (37, -1, 78)], 1.2)
    s.tube([(2, -1, 58), (30, -1, 70), (58, -1, 58)], 1.6)
    at = shirt(s, 0, 0, 10, 1.0)
    pts = rounded(17, 16, 26, 24, 2)
    s.line([at(u, v) for u, v in pts + pts[:1]], BOLD, dashed=True)
    for u, v in ((17, 16), (43, 16), (17, 40), (43, 40)):
        s.line([at(u - 1.4, v), at(u + 1.4, v)], BOLD)
    s.line([at(14, 3), at(46, 3)], DETAIL)
    badge(s, "plus", 66, 6, 22, 11)
