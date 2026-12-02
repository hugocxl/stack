from scenes.redraws._s4 import *

DESCRIPTION = "An interpreter's desk console has two channel dials, a gooseneck microphone and two headphone docks linked by a cord."


def draw(s):
    s.box(0, 0, 0, 140, 70, 14, 5)
    s.face([(0, 30, 14), (140, 30, 14), (140, 30, 26), (0, 30, 26)], EDGE)
    s.box(0, 0, 14, 140, 30, 12, 4)
    deck = G(0, 70, 14)
    for i, u in enumerate((26, 64)):
        s.disk(u, 50, 14, 9, 9, 5, BOLD if i == 0 else EDGE)
        top_ = G(u, 50, 19)
        path(s, top_, [(0, 0), (0, 6)], DETAIL)
        for k in range(7):
            a = radians(210 - k*40)
            path(s, deck, [(u + 11*cos(a), 20 + 11*sin(a)), (u + 13*cos(a), 20 + 13*sin(a))], DETAIL)
    for k in range(4):
        rect(s, deck, 88 + k*11, 14, 8, 8, 1.5, DETAIL)
    circle(s, deck, 132, 30, 2.4, BOLD)
    s.disk(110, 16, 26, 7, 7, 3)
    neck = smooth([(110, 16, 29), (110, 18, 52), (110, 30, 66), (110, 44, 70)], 6)
    s.tube(neck, 1.8)
    s.tube([(110, 44, 70), (110, 54, 68)], 4)
    for x in (30, 70):
        s.box(x - 10, 6, 26, 20, 18, 3, 2)
    s.tube(smooth([(40, 20, 29), (44, 44, 34), (60, 46, 34), (66, 20, 29)], 5), 1.2, DETAIL)
