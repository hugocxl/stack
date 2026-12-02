from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, accordion, route

DESCRIPTION = "An accordion-fold map lies open with a dotted walking route running across its folds from a start marker to a circled endpoint."


def draw(s):
    frames, at = accordion(s, 0, 0, 0, 4, 40, 100, 8)
    for f in frames:
        f.line([(4, 80), (36, 72)], GUIDE)
        f.line([(10, 12), (30, 40)], GUIDE)
    pts = [(12, 22), (30, 30), (52, 48), (72, 44), (92, 62), (120, 70), (142, 78)]
    route(at, pts, BOLD, dashed=True)
    f, (u, v) = at(*pts[0])
    f.at(0, 0, 0).key(u - 5, v - 5, 10, 10, 2.4, 5)
    f, (u, v) = at(*pts[-1])
    f.circle(u, v, 8, BOLD)
    f.circle(u, v, 2.2, BOLD)
