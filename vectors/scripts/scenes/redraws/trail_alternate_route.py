from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, accordion, route

DESCRIPTION = "A folded trail map lies open with a dashed trail blocked by a cross, and a solid detour route bending around the closed segment."


def draw(s):
    frames, at = accordion(s, 0, 0, 0, 4, 40, 100, 8)
    for f in frames:
        f.line([(4, 86), (36, 80)], GUIDE)
        f.line([(8, 6), (30, 30)], GUIDE)
    route(at, [(8, 50), (40, 52), (76, 50), (110, 52), (152, 50)], DETAIL, dashed=True)
    route(at, [(36, 52), (44, 80), (100, 82), (116, 52)], BOLD)
    f, (u, v) = at(78, 51)
    f.line([(u - 6, v - 6), (u + 6, v + 6)], BOLD)
    f.line([(u - 6, v + 6), (u + 6, v - 6)], BOLD)
    f, (u, v) = at(116, 52)
    f.line([(u - 3, v + 9), (u, v), (u + 6, v + 6)], BOLD)
