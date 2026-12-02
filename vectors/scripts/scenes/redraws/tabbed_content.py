from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front

DESCRIPTION = "A tabbed binder stands on its spine edge, three tabs along its top with the raised middle tab opening onto a picture and article lines."


def draw(s):
    for k, y in enumerate((-12, -6, 0)):
        p = front(s, 0, y, 0)
        p.plate([(0, 0), (120, 0), (120, 90), (0, 90)], 2)
    for i in range(3):
        x = 6 + i*38
        f = front(s, 0, -12 + 6*(1 if i == 1 else 0) + 6, 0)
        f.plate([(x, 90), (x + 32, 90), (x + 30, 100 + (4 if i == 1 else 0)), (x + 2, 100 + (4 if i == 1 else 0))], 2, BOLD if i == 1 else EDGE)
    p.rect(8, 40, 50, 40, 2, EDGE)
    p.line([(8, 40), (24, 60), (34, 50), (46, 66), (58, 46)], DETAIL)
    p.rules(66, 76, [44, 36, 44, 30, 40, 44, 34], 6)
    p.rules(8, 30, [100, 90, 100], 7, GUIDE)
