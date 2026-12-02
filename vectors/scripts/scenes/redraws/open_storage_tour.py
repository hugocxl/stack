from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A museum storage cabinet has its glass door swung open on a ring sculpture, with an admission ticket propped against its base.'


def draw(s):
    b = block(s, 0, 0, 0, 70, 50, 120)
    f = b.front
    f.face([(5, 5), (65, 5), (65, 115), (5, 115)])
    for z in (40, 78):
        f.line([(5, z), (65, z)], EDGE)
        f.line([(5, z - 2), (65, z - 2)], GUIDE)
    f.line([(5, 5), (5, 115), (65, 115)], GUIDE)
    s.tube([(35 + 14*cos(radians(t)), 30, 59 + 14*sin(radians(t))) for t in range(0, 361, 8)], 2.6, BOLD)
    block(s, 28, 22, 40, 14, 12, 4)
    for k in range(3):
        s.disk(14 + k*18, 30, 78, 5, 5, 8 + k*5)
    s.disk(22, 30, 2, 8, 8, 10)
    s.disk(48, 30, 2, 6, 6, 22)
    dr = F(s, (0, 50 + 56, 4), (0, -1, 0), (0, 0, 1))
    dr.plate(rr(56, 112, 1), 1.6)
    dr.rect(4, 4, 48, 104, 1, GUIDE)
    dr.line([(10, 70), (30, 90)], GUIDE)
    dr.circle(50, 56, 1.4, DETAIL)
    tk = lean(s, 24, 64, 0, 14)
    tk.plate([(0, 0), (40, 0), (40, 7), (37, 9), (40, 11), (40, 18), (0, 18), (0, 11), (3, 9), (0, 7)], .8, BOLD)
    tk.line([(28, 2), (28, 16)], DETAIL, dashed=True)
    tk.rules(5, 12, [18, 12], 5)
