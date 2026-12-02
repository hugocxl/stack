from scenes.redraws._s1 import BOLD, DETAIL, EDGE, circ, seg, slab, squircle, top, turned

DESCRIPTION = "A mouse on its pad ends a dotted trail through three visited points, its left button clicked."


def draw(s):
    pad = slab(s, top(0, 0, 1.6), squircle(120, 84, 6), 1.6)
    path = [(14, 66), (30, 52), (52, 60), (70, 34), (86, 40)]
    seg(s, pad, path, DETAIL, dashed=True)
    for k, (u, v) in enumerate(path[:4]):
        circ(s, pad, u, v, 3 if k else 2, EDGE)
        circ(s, pad, u, v, 1, DETAIL, n=10)
    cx, cy = 92, 30
    turned(s, [(.2, 0), (15, .5), (16, 3.5), (15.5, 8.5), (12.5, 13.5), (6, 16.5), (.2, 17)], cx, cy, 1.6)
    s.line([(cx - 15, cy, 10.5), (cx - 6, cy, 17.4), (cx, cy, 18.6)], DETAIL)
    s.line([(cx, cy - 15, 10), (cx, cy - 5, 17.4), (cx, cy, 18.6)], DETAIL)
    s.face([(cx - 14, cy - 1, 11.5), (cx - 11, cy - 8, 12), (cx - 4, cy - 13, 11.5), (cx - 1, cy - 14, 11),
            (cx - 1, cy - 5, 17.3), (cx - 6, cy - 1, 17)], BOLD)
    s.tube([(cx - 8, cy - 9, 3), (cx - 16, cy - 20, 1.6), (cx - 30, cy - 30, 1.6)], 1, EDGE)
