from scenes.redraws._s4 import *

DESCRIPTION = "A tabletop microphone faces a prompt card on a tent stand that shows a speech bubble."


def draw(s):
    a = 14
    back = plane((0, -60*sin(radians(a))*2, 0), (1, 0, 0), (0, sin(radians(a)), cos(radians(a))))
    s.face([back(0, 0), back(110, 0), back(110, 60), back(0, 60)], EDGE)
    c = lean(0, 0, 0, a)
    slab(s, c, squircle(110, 76, 3), 1.5)
    bubble_plate(s, sub(c, 20, 28), 70, 36, 1, EDGE)
    lines(s, c, 34, 54, [42, 30], 7)
    mic(s, 70, 60, 0, 44, 9)
