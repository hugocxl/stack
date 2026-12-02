from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, circle, drum_x, fx, oval, seg

DESCRIPTION = "An airliner model stands on a display stand, a dashed route from its stand bending to a connecting-gate sign with an arrow."


def draw(s):
    s.box(30, 14, 0, 40, 24, 4, 2)
    s.box(48, 24, 4, 4, 4, 26, .6)
    # Wings, flat, under the fuselage, and the tailplane.
    s.face([(42, -30, 36), (52, -30, 36), (64, 0, 36), (64, 60, 36), (52, 90, 36), (42, 90, 36), (46, 30, 36)], EDGE)
    s.face([(2, 12, 40), (10, 12, 40), (14, 30, 40), (10, 48, 40), (2, 48, 40), (6, 30, 40)], EDGE)
    drum_x(s, 0, 100, 30, 40, 8)
    drum_x(s, 100, 106, 30, 40, 6.5)
    end = drum_x(s, 106, 110, 30, 40, 4)
    s.face([(0, 30, 48), (14, 30, 48), (4, 30, 64), (0, 30, 64)], EDGE)
    for x in range(30, 92, 7):
        s.line([(x, 38, 42), (x + 3, 38, 42)], DETAIL)
    s.line([(96, 38, 44), (100, 38, 42)], DETAIL)
    s.line([(70, 38, 0), (150, 38, 0), (150, 96, 0)], GUIDE, dashed=True)
    s.box(146, 96, 0, 8, 8, 3, 1)
    s.box(148.5, 98.5, 3, 3, 3, 30, .5)
    s.box(134, 98, 33, 30, 4, 16, 1.5, ink=BOLD)
    s.line([(140, 102.02, 41), (156, 102.02, 41)], BOLD)
    s.line([(152, 102.02, 45), (156, 102.02, 41), (152, 102.02, 37)], BOLD)
