from scenes.redraws._s4 import *

DESCRIPTION = "A projected picture fills a stand-up screen between a presenter's microphone and a lit recording lamp."


def draw(s):
    for x in (0, 140):
        s.box(x - 10, -14, 0, 20, 28, 4, 2)
        s.tube([(x, 0, 4), (x, 0, 120)], 2.2)
    s.box(-6, -4, 120, 152, 8, 6, 3)
    scr = F(0, 0, 36)
    s.face([scr(0, 0), scr(140, 0), scr(140, 82), scr(0, 82)], EDGE)
    photo(s, scr, 10, 8, 120, 66, EDGE)
    mic(s, 20, 70, 0, 44, 8)
    stack_light(s, 140, 70, 0, 1, lit=0, r=8, h=12)
