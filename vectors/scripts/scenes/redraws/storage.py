from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, cylinder, rod

DESCRIPTION = "A disk platter floats above a spindle stack of drive platters with spacers between them."


def draw(s):
    cylinder(s, 0, 0, 0, 58, 10)
    for k in range(4):
        z = 10 + k*12
        cylinder(s, 0, 0, z, 16, 6)
        cylinder(s, 0, 0, z + 6, 52, 3)
        s.ellipse(0, 0, z + 9, 36, 36, GUIDE, -45, 135)
    rod(s, (0, 0, 58), (0, 0, 70), 5)
    cylinder(s, 0, 0, 96, 52, 4, BOLD)
    s.ellipse(0, 0, 100, 12, 12, BOLD)
    s.ellipse(0, 0, 100, 34, 34, DETAIL)
