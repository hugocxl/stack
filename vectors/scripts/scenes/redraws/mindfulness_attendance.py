from scenes.redraws._s5 import *  # noqa: F401,F403
from geometry import DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._w4 import front_surface

DESCRIPTION = 'A round meditation cushion rests on its mat beside a small singing bowl, with an attendance check badge.'


def draw(s):
    from scenes.redraws._sf import turned
    slab(s, -50, -40, 0, 116, 84, 2, 6)
    turned(s, [(.5, 0), (30, 0), (36, 4), (38, 10), (35, 17), (28, 21), (.5, 22)], 0, 0, 2, EDGE, steps=4)
    s.ellipse(0, 0, 13, 37, 37, DETAIL, -40, 140)
    for a in range(0, 360, 30):
        s.line([(14*cos(radians(a)), 14*sin(radians(a)), 22.6), (24*cos(radians(a)), 24*sin(radians(a)), 21)], GUIDE)
    turned(s, [(.5, 0), (6, 0), (11, 3), (13, 9), (13.5, 10)], 42, 30, 2, EDGE, steps=3)
    s.ellipse(42, 30, 12, 11.6, 11.6, DETAIL)
    s.tube([(30, 44, 3), (50, 46, 3)], 1.4)
    badge(s, "check", 26, 20, 46, 12)


# Shared with other figures.
def meditation_pass(s):
    """Use one thick, notched class pass for the two meditation states."""
    face = front_surface(s, angle=-31, z=5, lean=.45)
    face.slab([(3, 0), (77, 0), (82, 4), (82, 21), (77, 25), (82, 29),
               (82, 46), (77, 50), (3, 50), (0, 47), (0, 29), (5, 25),
               (0, 21), (0, 3)], 5)
    face.line([(63, 5), (63, 45)], DETAIL, dashed=True)
    face.outline([(32, 17), (27, 22), (26, 29), (32, 38),
                  (38, 29), (37, 22)], EDGE)
    face.line([(32, 17), (23, 18), (16, 23), (13, 31), (21, 30), (26, 27)], EDGE)
    face.line([(32, 17), (41, 18), (48, 23), (51, 31), (43, 30), (38, 27)], EDGE)
    face.line([(23, 12), (41, 12)], DETAIL)
    return face
