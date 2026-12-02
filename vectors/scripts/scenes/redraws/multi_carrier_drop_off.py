from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A shared parcel drop box takes a carton through its wide pull-down intake chute, three different carrier emblems lined up beneath.'


def draw(s):
    b = block(s, 0, 0, 0, 90, 60, 100)
    f = b.front
    f.rect(5, 5, 80, 46, 2, DETAIL)
    f.rect(35, 40, 20, 4, 1.5, EDGE)
    for i, kind in enumerate(("circle", "triangle", "square")):
        x = 18 + i*27
        f.rect(x - 10, 60, 20, 14, 2, EDGE)
        if kind == "circle":
            f.circle(x, 67, 4.6, DETAIL)
        elif kind == "triangle":
            f.loop([(x - 5, 63), (x + 5, 63), (x, 71)], DETAIL)
        else:
            f.rect(x - 4, 63, 8, 8, 0, DETAIL)
    f.rect(5, 80, 80, 14, 2, EDGE)
    f.line([(10, 87), (80, 87)], DETAIL)
    b.side.slots(8, 70, 14, 18, 3.4)
    b.top.rect(10, 12, 70, 36, 2, EDGE)
    b.top.rect(12, 14, 66, 32, 1.5, GUIDE)
    c = block(s, 22, 18, 100, 46, 26, 20, BOLD)
    c.top.line([(23, 0), (23, 26)], DETAIL)
    c.front.rect(4, 5, 14, 9, 1, DETAIL)
    c.side.line([(13, 0), (13, 20)], DETAIL)
