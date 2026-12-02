from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A parking validator takes a notched ticket printed with a P, its slot light showing a bold check.'


def draw(s):
    b = block(s, 0, 0, 0, 60, 44, 96)
    f = b.front
    f.rect(6, 52, 48, 30, 3, EDGE)
    f.rect(10, 56, 40, 22, 2, DETAIL)
    tick(f, 24, 63, 10, BOLD)
    f.rect(12, 38, 36, 5, 2, EDGE)
    f.rect(6, 8, 48, 22, 2, DETAIL)
    b.side.slots(8, 40, 10, 40, 3.4)
    tk = top(s, 14, 70, 40)
    tt = tk.raised([(0, 0), (32, 0), (32, 10), (29, 13), (32, 16), (32, 26), (0, 26)], .8, BOLD)
    tt.line([(6, 6), (6, 20), (12, 20)] + [(12 + 4*cos(radians(a)), 16 + 4*sin(radians(a))) for a in range(90, -91, -20)] + [(6, 12)], BOLD)
    tt.line([(24, 2), (24, 24)], DETAIL, dashed=True)
