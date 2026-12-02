from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, lanyard_badge, profile

DESCRIPTION = "Three staff credentials hang side by side from hooks on a team directory board, the middle one bold."


def draw(s):
    b = front(s, -10, -20, 0)
    b.plate([(0, 0), (220, 0), (220, 150), (0, 150)], 6)
    b.rect(10, 130, 80, 10, 2, EDGE)
    for i in range(3):
        x = i*72
        c = lanyard_badge(s, x, -10, 10, 60, 84, BOLD if i == 1 else EDGE) if False else None
        h = front(s, x, -10, 14)
        h.plate(__import__("geometry").rounded(0, 0, 60, 88, 6), 3, BOLD if i == 1 else EDGE)
        h.rect(23, 80, 14, 3, 1.5, DETAIL)
        profile(h, 30, 56, 14, BOLD if i == 1 else EDGE)
        h.rules(10, 30, [40, 30], 7)
        s.line([(x + 30, -10, 102), (x + 20, -14, 118), (x + 30, -18, 124), (x + 40, -14, 118), (x + 30, -10, 102)], DETAIL)
