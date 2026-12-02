from scenes.redraws._s4 import *

DESCRIPTION = "A stack of lesson handouts is gripped at its top edge by a binder clip, the top sheet showing a diagram exercise."


def draw(s):
    for i in range(5):
        sheet(s, -i*1.2, i*1.6, i*1.4, 110, 140, fold=0, depth=1.2)
    top = G(-4*1.2, 140 + 4*1.6, 7)
    loop(s, top, [(12, 120), (30, 128), (48, 120), (30, 112)], EDGE)
    lines(s, top, 56, 124, [36], 6, EDGE)
    rect(s, top, 12, 56, 86, 46, 2, DETAIL)
    loop(s, top, [(24, 64), (50, 92), (76, 64)], EDGE)
    circle(s, top, 76, 86, 6, EDGE)
    lines(s, top, 12, 42, [80, 70, 76, 50], 8)
    binder_clip(s, 36, 8, 7, 36)
