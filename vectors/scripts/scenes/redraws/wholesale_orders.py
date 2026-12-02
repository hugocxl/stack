from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, side

DESCRIPTION = "A loaded pallet carries six taped cases in two layers, an order sheet tucked into the front of the top layer."


def draw(s):
    s.box(0, 0, 0, 120, 80, 4, .5)
    for x in (0, 54, 108):
        s.box(x, 0, 4, 12, 80, 8, .5)
    s.box(0, 0, 12, 120, 80, 4, .5)
    fs = front(s, 0, 80, 0)
    for x in (12, 66):
        fs.line([(x, 4), (x, 12)], DETAIL)
    for layer in range(2):
        z = 16 + layer*30
        for i in range(3):
            for j in range(2):
                pass
        for j in (0, 1):
            for i in range(3):
                x, y = i*40, j*40
                s.box(x, y, z, 40, 40, 30, .8)
                s.line([(x + 20, y, z + 30), (x + 20, y + 40, z + 30)], DETAIL)
                front(s, x, y + 40, z).line([(20, 30), (20, 22)], DETAIL)
    sheet = front(s, 44, 80, 50)
    sheet.plate([(0, 0), (32, 0), (32, 40), (0, 40)], .8, BOLD)
    sheet.rect(4, 30, 12, 6, 1, DETAIL)
    for k in range(3):
        sheet.line([(4, 22 - k*7), (20, 22 - k*7)], DETAIL)
        sheet.rect(23, 20 - k*7, 5, 4, .8, EDGE)
