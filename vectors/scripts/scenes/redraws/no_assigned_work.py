from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An empty desk in-tray holds nothing but the dashed outline of a task sheet waiting to be dropped in.'


def draw(s):
    close = tray(s, 0, 0, 0, 100, 130, 16)
    t = top(s, 0, 130, 2)
    t.rect(12, 12, 76, 104, 1.5, BOLD, dashed=True)
    t.line([(26, 96), (70, 96)], GUIDE, dashed=True)
    close()
    f = front(s, 0, 130, 0)
    f.rect(38, 5, 24, 6, 1.5, DETAIL)
    for x in (8, 88):
        post(s, x, 10, 16, 20, 1.2)
        post(s, x, 120, 16, 20, 1.2)
