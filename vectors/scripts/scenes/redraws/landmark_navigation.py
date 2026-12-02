from scenes.redraws._s4 import *

DESCRIPTION = "A dashed route crosses a plaza to a tall clock tower with a clock face on each visible side and a pyramid roof."


def draw(s):
    s.box(-10, -10, 0, 60, 60, 6, 2)
    s.box(0, 0, 6, 40, 40, 110, 1)
    for k in range(1, 5):
        s.line([(0, 40, 6 + k*18), (40, 40, 6 + k*18)], GUIDE)
        s.line([(40, 40, 6 + k*18), (40, 0, 6 + k*18)], GUIDE)
    s.box(-4, -4, 116, 48, 48, 30, 1)
    clock_face(s, F(0, 44, 116), 24, 15, 11, 300, 60)
    clock_face(s, R(44, 44, 116), 24, 15, 11, 300, 60)
    s.box(-6, -6, 146, 52, 52, 4, 1)
    apex = (20, 20, 186)
    s.face([(-6, 46, 150), (46, 46, 150), apex], EDGE)
    s.face([(46, 46, 150), (46, -6, 150), apex], EDGE)
    rect(s, F(0, 40, 6), 12, 0, 16, 26, 6, DETAIL)
    g = G(0, 0, 0)
    path(s, g, [(20, -54), (20, -76), (-40, -76), (-40, -110)], DETAIL, dashed=True)
    pin(s, -40, 110, 0, 9, BOLD)
