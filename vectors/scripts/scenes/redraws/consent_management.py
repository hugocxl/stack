from scenes.redraws._s1 import BOLD, DETAIL, EDGE, circ, front, rbox, rr, seg, slab, squircle

DESCRIPTION = "A wall plate holds three toggle switches for separate consent categories, two on and one switched off in bold."


def draw(s):
    slab(s, front(0, 0, 0), squircle(120, 60, 5), 4)
    for k, on in enumerate((True, False, True)):
        u = 14 + k*36
        ink = BOLD if not on else EDGE
        at = front(0, 0.1, 0)
        rr(s, at, u, 12, 20, 34, 3, EDGE)
        rr(s, at, u + 6, 22, 8, 14, 2, DETAIL)
        z = 29
        if on:
            rbox(s, (u + 7, 0, z), (6, 0, 0), (0, 14, 6), (0, 0, -3), ink)
        else:
            rbox(s, (u + 7, 0, z), (6, 0, 0), (0, 14, -6), (0, 0, 3), ink)
        circ(s, at, u + 10, 6, 1.2, DETAIL, n=12)
        if on:
            circ(s, at, u + 10, 6, .6, EDGE, n=10)
