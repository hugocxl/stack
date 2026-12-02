from scenes.redraws._s4 import *

DESCRIPTION = "A pen rests on the signature line of a lease headed by a house, with the house keys lying beside it."


def draw(s):
    sh = sheet(s, 0, 0, 0, 110, 140, fold=14)
    loop(s, sh, [(10, 110), (30, 110), (30, 122), (20, 130), (10, 122)], EDGE)
    lines(s, sh, 38, 124, [40, 30], 7, EDGE)
    lines(s, sh, 10, 96, [86, 80, 88, 70, 84, 60], 8)
    path(s, sh, [(50, 22), (100, 22)], DETAIL)
    path(s, sh, smooth([(54, 26), (60, 32), (66, 24), (72, 30), (80, 25)], 3), BOLD)
    s.tube([(80, 140 - 25, 6), (150, 140 - 25 - 0, 6)], 3.4, BOLD)
    s.line([(79, 140 - 27.5, 6), (72, 140 - 25, 2), (79, 140 - 22.5, 6)], BOLD)
    s.tube([(150, 115, 6), (164, 115, 6)], 3.8)
    key(s, 140, 40, 0, 50, 10)
