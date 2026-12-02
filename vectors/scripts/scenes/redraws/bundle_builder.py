from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, cyl, lip, seg, top, tray, turned

DESCRIPTION = "An open gift box holds a bottle, a jar and a boxed item bundled together, with a plus badge for adding more."


def contents(s, floor, w, d, h):
    x, y, z = floor(0, 0)
    blk(s, x + 6, y + 6, z, 26, 20, 30, 1.5, BOLD)
    s.line([(x + 19, y + 6, z + 30), (x + 19, y + 26, z + 30), (x + 19, y + 26, z + 20)], DETAIL)
    turned(s, [(7, 0), (7, 22), (5, 27), (2.5, 31), (2.5, 38), (3, 39), (0.2, 39)], x + 45, y + 16, z)
    cyl(s, x + 22, y + 38, z, 9, 20)
    s.ellipse(x + 22, y + 38, z + 16, 9, 9, DETAIL, -45, 135)


def draw(s):
    tray(s, 0, 0, 0, 66, 56, 22, 2.4, contents)
    fr = top(0, 0, 22)
    for k in (-3, 3):
        s.line([(33 + k, 56, 0), (33 + k, 56, 22)], DETAIL)
        s.line([(66, 28 + k, 0), (66, 28 + k, 22)], DETAIL)
    badge(s, "plus", 66, 58, 34, 11)
