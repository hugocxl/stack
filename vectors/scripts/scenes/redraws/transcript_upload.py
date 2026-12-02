from geometry import rounded
from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front

DESCRIPTION = "A handheld voice recorder with a speaker grille shows lines of transcription on its screen and carries an upload badge."


def draw(s):
    body = front(s, 0, 0, 0)
    body.plate(rounded(0, 0, 54, 120, 12), 14)
    s.box(54 - 1, -10, 70, 2, 4, 20, .5)
    for j in range(5):
        for i in range(6):
            body.circle(10 + i*6.8, 100 + j*3.6 - 6, .8, DETAIL)
    scr = body.at(0, 0, 0)
    scr.raised(rounded(7, 48, 40, 34, 3), 1, EDGE)
    sc = body.at(0, 0, 1)
    sc.rules(11, 76, [30, 24, 30, 18], 6, BOLD)
    sc.line([(11, 52), (43, 52)], GUIDE)
    keys = body.at(0, 0, 0)
    keys.raised(__import__("geometry").oval(27, 26, 9, 9, 0, 360, 32)[:-1], 2, EDGE)
    keys.circle(27, 26, 3, DETAIL) if False else None
    for x in (10, 44):
        keys.raised(__import__("geometry").oval(x, 26, 4, 4, 0, 360, 24)[:-1], 1.4)
    rk = body.at(0, 0, 2)
    rk.circle(27, 26, 3.4, BOLD)
    badge(s, "up", 54, 4, 100, 12)
