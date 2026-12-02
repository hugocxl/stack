from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fy, fz, oval, rrect, seg

DESCRIPTION = "A reel-to-reel tape deck runs its tape past the head, where one short stretch of tape is marked bold."


def reel(s, x, y, z):
    s.disk(x, y, z, 26, 26, 3)
    for r in (20, 8):
        s.line([(x + a, y + b, z + 3) for a, b in oval(0, 0, r, r, count=72)], DETAIL)
    for a in (0, 120, 240):
        from math import cos, radians, sin
        s.line([(x + 9*cos(radians(a)), y + 9*sin(radians(a)), z + 3), (x + 19*cos(radians(a)), y + 19*sin(radians(a)), z + 3)], DETAIL)
    s.disk(x, y, z + 3, 3, 3, 4)


def draw(s):
    W, D = 140, 86
    s.box(0, 0, 0, W, D, 12, 4)
    top = fz(0, 0, 12)
    rrect(s, top, 6, 6, W - 12, D - 30, 2, DETAIL)
    for k in range(5):
        rrect(s, top, 20 + k*14, D - 18, 10, 8, 1.5, DETAIL)
    circle(s, top, W - 20, D - 14, 6, EDGE)
    reel(s, 34, 32, 12)
    reel(s, 106, 32, 12)
    # The tape path runs down past the head block between the reels.
    s.box(62, 52, 12, 16, 8, 8, 1.5)
    s.line([(34 - 26*.0, 32 + 26, 16), (62, 60, 16)], EDGE)
    s.line([(62, 60.2, 16), (78, 60.2, 16)], BOLD)
    s.line([(78, 60, 16), (106, 32 + 26, 16)], EDGE)
    for x in (56, 84):
        s.disk(x, 60, 12, 2.6, 2.6, 7)
