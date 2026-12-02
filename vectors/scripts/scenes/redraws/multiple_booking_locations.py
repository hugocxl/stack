from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A folded map lies open in accordion panels with three booking pins standing on it, the centre pin outlined in bold.'


def draw(s):
    a = radians(14)
    pw, d = 46, 96
    x = 0
    for k in range(4):
        up = k % 2 == 0
        if up:
            f = F(s, (x, d, 0), (cos(a), 0, sin(a)), (0, -1, 0))
        else:
            f = F(s, (x, d, pw*sin(a)), (cos(a), 0, -sin(a)), (0, -1, 0))
        f.face([(0, 0), (pw, 0), (pw, d), (0, d)])
        f.line([(0, 30 + k*6), (pw, 44 + k*4)], DETAIL)
        f.line([(12 + k*3, 0), (20 + k*2, d)], GUIDE)
        if k == 1:
            f.line([(0, 70), (pw, 62)], DETAIL)
        x += pw*cos(a)
    for i, (px, py) in enumerate(((30, 36), (90, 54), (150, 30))):
        zz = 4 if i != 1 else 6
        pin(s, px, py, zz + 4, 10 if i != 1 else 12, ink=BOLD if i == 1 else EDGE)
