from geometry import BOLD, DETAIL, oval
from scenes.redraws._w5 import luggage, panel, pin_outline

DESCRIPTION = "A location pin is printed on a tag hanging from the handle of a rolling suitcase."


def draw(s):
    luggage(s)
    s.tube([(30, 10, 67), (36.5, 15, 64), (43, 20, 61)], .85)
    face = lambda x, z: (x, 20, z)
    panel(s, [(39, 59), (47, 63), (56, 57), (56, 40), (54, 38), (39, 38), (37, 40), (37, 55)], face, 2)
    s.line([face(x, z) for x, z in oval(45, 58, 1.6, 1.6, count=18)], DETAIL)
    outline = pin_outline(46.5, 49, 5.8)
    s.line([face(x, z) for x, z in outline + outline[:1]], BOLD)
    s.line([face(x, z) for x, z in oval(46.5, 49, 2.15, 2.15, count=20)], BOLD)
