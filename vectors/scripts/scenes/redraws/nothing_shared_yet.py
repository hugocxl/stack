from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A desk file sorter stands empty, a dashed folder outline in its first slot and a share arrow on its front panel.'


def draw(s):
    close = tray(s, 0, 0, 0, 70, 110, 50)
    for k in range(1, 4):
        yy = k*27
        s.face([(1.6, yy, 2), (68.4, yy, 2), (68.4, yy, 44), (1.6, yy, 44)])
    fd = front(s, 6, 100, 4)
    fd.loop([(0, 0), (58, 0), (58, 52), (36, 52), (33, 58), (14, 58), (11, 52), (0, 52)], BOLD, dashed=True)
    close()
    f = front(s, 0, 110, 0)
    from scenes.redraws._kit import arrow
    f.line([(22, 20), (40, 20), (46, 28)], BOLD)
    f.line([(41, 29), (46, 28), (47, 23)], BOLD)
