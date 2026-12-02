from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A filing-cabinet drawer stands pulled open with its hanging rails bare, only a dashed folder outline inside it.'


def draw(s):
    b = block(s, 0, 0, 0, 70, 70, 120)
    f = b.front
    for j in (0, 2):
        f.rect(4, 4 + j*39, 62, 35, 1.5, EDGE)
        f.rect(25, 28 + j*39, 20, 4, 1.4, DETAIL)
        f.rect(27, 18 + j*39, 16, 6, 1, GUIDE)
    f.face([(4, 43), (66, 43), (66, 78), (4, 78)])
    close = tray(s, 5, 40, 45, 60, 76, 30)
    for x in (9, 61):
        s.line([(x, 44, 72), (x, 112, 72)], DETAIL)
    fd = front(s, 12, 80, 48)
    fd.loop([(0, 0), (46, 0), (46, 22), (30, 22), (28, 26), (16, 26), (14, 22), (0, 22)], BOLD, dashed=True)
    close()
    ff = front(s, 5, 116, 45)
    ff.rect(20, 18, 20, 4, 1.4, EDGE)
    ff.rect(22, 8, 16, 6, 1, DETAIL)
