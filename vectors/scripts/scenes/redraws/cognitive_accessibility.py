from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, leg, top

DESCRIPTION = "A three-step stool with a handrail rises in plain stages, each riser marked with one more dot than the last."


def draw(s):
    for k in range(3):
        x = k*36
        h = 20 + k*20
        ink = BOLD if k == 2 else EDGE
        blk(s, x, 0, 0, 36, 56, h, 1.5, ink)
        riser = front(x, 56, 0)
        for i in range(k + 1):
            circ(s, riser, 10 + i*8, h/2, 2.6, ink)
        tread = top(x, 0, h)
        for v in (30, 38, 46):
            s.line([tread(4, v), tread(32, v)], DETAIL)
    leg(s, 104, 4, 60, 96, 1.8)
    leg(s, 104, 52, 60, 96, 1.8)
    s.tube([(104, 4, 96), (104, 52, 96)], 1.8, EDGE)
