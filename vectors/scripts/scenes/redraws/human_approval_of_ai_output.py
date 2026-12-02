from scenes.redraws._s4 import *

DESCRIPTION = "A generated sheet marked with a sparkle rests in the inspection slot of a desk station while its approval lever is still raised."


def draw(s):
    s.box(0, 0, 0, 116, 74, 16, 5)
    top = G(0, 74, 16)
    rect(s, top, 8, 10, 70, 54, 3, DETAIL)
    rect(s, top, 86, 46, 20, 8, 2, DETAIL)
    rect(s, top, 86, 32, 20, 8, 2, DETAIL)
    sh = sheet(s, 13, 15, 16, 60, 44, fold=9)
    sparkle(s, sh, 12, 31, 6, EDGE)
    lines(s, sh, 22, 33, [26], 6, EDGE)
    lines(s, sh, 7, 20, [44, 38, 24], 5.5)
    side = R(116, 74, 0)
    slab(s, side, oval(30, 8, 9, 9, count=48)[:-1], 2)
    circle(s, side, 30, 8, 4, DETAIL)
    s.tube([(118.5, 44, 8), (118.5, 30, 46)], 2.6, BOLD)
    turned(s, [(.1, 0), (5, 2), (6, 6), (5, 10), (.1, 12)], 118.5, 30, 42, BOLD, steps=3)
