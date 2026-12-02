from scenes.redraws._s0 import BOLD, EDGE, letter, tray, xz

DESCRIPTION = "Two small token trays marked A and B sit beside one large reference tray filled row after row with tokens."


def draw(s):
    floor = tray(s, 62, -6, 0, 70, 82, 6)
    for j in range(7):
        for i in range(6):
            s.disk(70 + i*10, 2 + j*10.2, floor, 3.6, 3.6, 2.2, BOLD if (i, j) == (5, 6) else EDGE)
    for y0, name in ((0, "A"), (40, "B")):
        floor = tray(s, 0, y0, 0, 40, 34, 9)
        face = xz(0, y0 + 34, 0)
        letter(s, face, name, 20, 1.6, 5.6, BOLD)
        for j in range(2):
            for i in range(3):
                s.disk(9 + i*11, y0 + 11 + j*12, floor, 3.6, 3.6, 2.2)
