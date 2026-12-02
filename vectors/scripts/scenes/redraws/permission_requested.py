from geometry import DETAIL, EDGE, oval, rounded
from scenes.redraws._kit import badge
from scenes.redraws.page_moved import Surface

def access_pass(s):
    face = Surface(s, (8, 0, 0), lean=.26, side=True)
    face.plate(rounded(0, 0, 57, 78, 7), 4)
    face.frame(18, 65, 21, 5, 2, EDGE)
    face.loop(oval(28.5, 43, 15, 15, count=36)[:-1], DETAIL)
    keyhole = oval(28.5, 46, 5, 5, -52, 232, 24)
    face.loop([*keyhole, (23.5, 34), (33.5, 34)], EDGE)
    face.line([(15, 16), (42, 16)])
    face.line([(20, 10), (37, 10)])
    return face


# Redrawn as a true isometric drawing.
from geometry import BOLD
from scenes.redraws._s6 import door, panel

DESCRIPTION = "A closed door has an access reader beside it whose display shows a bold clock while the request waits."


def reader(s, kind):
    body = panel(s, 62, 9, 30, 24, 38, 4, 3)
    scr = body.raise_(4, 21, 16, 13, 1, 2)
    scr.glyph(kind, 8, 6.5, 4.6, BOLD)
    for j in range(2):
        for i in range(3):
            body.raise_(3.5 + i*6, 4 + j*7, 5, 5, 1, 1.2)


def draw(s):
    door(s, 0, 4, 0, 44, 80, 5)
    reader(s, "clock")
