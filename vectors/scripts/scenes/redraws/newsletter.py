from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A tabletop magazine holder displays the latest illustrated issue standing in front of two earlier ones.'


def draw(s):
    close = tray(s, 0, 0, 0, 100, 40, 30)
    for k, ink in ((0, EDGE), (1, EDGE), (2, BOLD)):
        y = 8 + k*10
        m = lean(s, 6 + k*2, y, 2, 14 - k*4)
        m.plate(rr(84, 96 - k*6, 1.2), 2, ink)
        if k == 2:
            m.rect(6, 70, 72, 12, 1, EDGE)
            m.rect(6, 28, 44, 34, 1, DETAIL)
            m.line([(8, 30), (20, 46), (30, 38), (38, 50), (48, 30)], DETAIL)
            m.circle(40, 54, 3, DETAIL)
            m.rules(56, 60, [22, 18, 22, 14], 6)
    close()
    f = front(s, 0, 40, 0)
    f.rect(30, 12, 40, 8, 1.5, DETAIL)
