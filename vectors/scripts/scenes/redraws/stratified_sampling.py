from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, cylinder, top, turned

DESCRIPTION = "A glass sampling jar holds three settled layers, and one matching token from each layer lies in a row in front of it."


def draw(s):
    turned(s, [(34, 0), (36, 4), (36, 92), (30, 98), (30, 104), (.01, 104)], 0, 0, 0)
    for z, ink in ((30, EDGE), (60, EDGE), (88, DETAIL)):
        s.ellipse(0, 0, z, 36, 36, ink, -45, 135)
    for z in (15, 45):
        for k in range(4):
            s.ellipse(-20 + k*13, 30, z, 2, 2, GUIDE)
    cylinder(s, 0, 0, 104, 32, 8)
    y = 80
    cylinder(s, -50, y, 0, 9, 5, EDGE)
    s.box(-12, y - 8, 0, 16, 16, 10, 1.5, BOLD)
    turned(s, [(9, 0), (.01, 16)], 40, y, 0)
