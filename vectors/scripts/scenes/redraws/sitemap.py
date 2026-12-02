from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "On a board, a raised home tile feeds through one shared connector groove into three smaller page tiles."


def draw(s):
    b = top(s, 0, 120, 0)
    b.plate(__import__("geometry").rounded(0, 0, 160, 120, 8), 6)
    home = b.key(56, 76, 48, 32, 8, 3, BOLD)
    home.loop([(72, 88), (88, 88), (88, 96), (80, 102), (72, 96)], BOLD)
    b.line([(80, 76), (80, 62)], EDGE)
    b.line([(28, 62), (132, 62)], EDGE)
    for x in (28, 80, 132):
        b.line([(x, 62), (x, 48)], EDGE)
        t = b.key(x - 18, 18, 36, 30, 4, 2.5)
        t.rules(x - 13, 40, [22, 16, 20], 6, DETAIL)
