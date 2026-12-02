from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A parts-bin rack has one bin pulled forward holding a spare gear, tagged with a reservation clock.'


def draw(s):
    from scenes.redraws._sf import gear
    b = block(s, 0, 0, 0, 120, 50, 80)
    for j in range(3):
        for i in range(3):
            if (i, j) == (1, 1):
                continue
            g = b.front.at(4 + i*38.6, 4 + j*25.5)
            g.rect(0, 0, 35, 22, 1.5, EDGE)
            g.rect(10, 15, 15, 4, 1, DETAIL)
    x, z = 4 + 38.6, 4 + 25.5
    b.front.face([(x, z), (x + 35, z), (x + 35, z + 22), (x, z + 22)])
    close = tray(s, x + 1, 40, z, 33, 40, 16)
    gt = top(s, x + 17.5, 62, z + 4)
    gt.raised(gear(13, 10), 4, BOLD).circle(0, 0, 4, BOLD)
    close()
    tg = front(s, x + 8, 80.5, z + 2)
    tg.plate(circ(0, 0, 7), 1.6, BOLD)
    clock_face(tg, 0, 0, 5, EDGE, BOLD)
