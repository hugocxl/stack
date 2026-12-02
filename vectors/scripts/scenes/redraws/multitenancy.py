from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'One apartment building houses three separate tenants, each floor with its own door, mailbox and window row off a shared stair.'


def draw(s):
    b = block(s, 0, 0, 0, 96, 64, 126)
    f = b.front
    for j in range(3):
        y = 6 + j*40
        f.line([(0, y - 6), (96, y - 6)], DETAIL) if j else None
        ink = BOLD if j == 1 else EDGE
        f.rect(8, y, 18, 30, 0, ink)
        f.circle(22, y + 15, 1, DETAIL)
        for k in range(3):
            f.rect(36 + k*18, y + 12, 12, 16, 0, DETAIL)
            f.line([(42 + k*18, y + 12), (42 + k*18, y + 28)], GUIDE)
        f.rect(36, y + 2, 10, 6, 1, ink)
    for k in range(4):
        b.side.rect(8 + k*14, 20, 8, 90, 0, GUIDE) if k == 9 else None
    for j in range(3):
        for k in range(3):
            b.side.rect(10 + k*18, 18 + j*40, 10, 14, 0, DETAIL)
    p = block(s, -6, -6, 126, 108, 76, 5)
