from scenes.redraws._s1 import BOLD, DETAIL, EDGE, circ, frame, lines, slab, squircle, tilt

DESCRIPTION = "A roadmap board on an easel carries sticky-note ideas voted on with dot stickers, the top-voted idea in bold."


def draw(s):
    for x in (10, 86):
        s.tube([(x, 22, 0), tilt(0, 8, 0, 78)(x, 92)], 1.8, EDGE)
    s.tube([(48, -18, 0), tilt(0, 8, 0, 78)(48, 70)], 1.6, EDGE)
    at = tilt(0, 8, 20, 78)
    inner = frame(s, at, 96, 70, 3)
    s.box(0, 6, 18, 96, 6, 2, 1)
    for col, u in enumerate((6, 34, 62)):
        for row, v in enumerate((38, 10)):
            ink = BOLD if (col, row) == (1, 0) else EDGE
            note = slab(s, lambda a, b, u=u, v=v: inner(u + a, v + b), squircle(20, 20, .5), .4, ink)
            lines(s, lambda a, b, u=u, v=v: inner(u + a, v + b), 4, 15, (12, 9), 3.5, DETAIL)
            for d in range((5, 2, 3, 1, 2, 0)[col*2 + row]):
                circ(s, inner, u + 4 + d*3.4, v + 4, 1.2, ink, n=12)
