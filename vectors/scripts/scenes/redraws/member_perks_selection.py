from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Three wrapped perk boxes sit on a tray, and the middle box has its lid lifted to choose it.'


def draw(s):
    slab(s, 0, 0, 0, 132, 52, 5, 4)
    for i, x in enumerate((10, 52, 94)):
        if i == 1:
            b = block(s, x, 12, 5, 28, 28, 20, BOLD)
            b.front.line([(14, 0), (14, 20)], DETAIL)
            b.side.line([(14, 0), (14, 20)], DETAIL)
            l = block(s, x - 2, 10, 39, 32, 32, 7, BOLD)
            l.front.line([(16, 0), (16, 7)], DETAIL)
            l.side.line([(16, 0), (16, 7)], DETAIL)
            l.top.line([(16, 0), (16, 32)], DETAIL)
            l.top.line([(0, 16), (32, 16)], DETAIL)
            s.tube([(x + 14, 26, 46)] + [(x + 14 + 6*cos(radians(a)), 26, 52 + 5*sin(radians(a))) for a in range(-90, 271, 20)], 1)
        else:
            b = block(s, x, 12, 5, 28, 28, 20)
            l = block(s, x - 1.5, 10.5, 25, 31, 31, 6)
            for face in (b.front, b.side):
                face.line([(14, 0), (14, 20)], DETAIL)
            l.front.line([(15.5, 0), (15.5, 6)], DETAIL)
            l.side.line([(15.5, 0), (15.5, 6)], DETAIL)
            l.top.line([(15.5, 0), (15.5, 31)], DETAIL)
            l.top.line([(0, 15.5), (31, 15.5)], DETAIL)
