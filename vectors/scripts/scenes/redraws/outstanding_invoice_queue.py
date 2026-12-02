from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Three stacked letter trays each hold an invoice waiting in the queue, the top one tagged with a small clock.'


def draw(s):
    for i in range(3):
        z = i*24
        close = tray(s, 0, 0, z, 100, 74, 14)
        inv = top(s, 8 + i*3, 90 - i*4, z + 2)
        p = inv.raised(rr(70, 76, 1), .8, BOLD if i == 2 else EDGE)
        p.rules(6, 66, [26, 18], 5)
        p.line([(46, 66), (62, 66)], EDGE)
        for k in range(3):
            p.line([(6, 50 - k*7), (40, 50 - k*7)], DETAIL)
            p.line([(52, 50 - k*7), (62, 50 - k*7)], DETAIL)
        close()
        for x, y in ((3, 3), (97, 3), (97, 71), (3, 71)):
            post(s, x, y, z + 14, 10, 1) if i < 2 else None
    tg = front(s, 70, 92, 50)
    tg.plate(circ(0, 0, 9), 2, BOLD)
    clock_face(tg, 0, 0, 6, EDGE, BOLD)
