from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, loop, oval, plate, squircle
from scenes.redraws._sf import left_face

DESCRIPTION = "An open-ended wrench hangs from the service valve at the foot of a column radiator."


def draw(s):
    s.box(-12, -14, 18, 4, 8, 6, 1)
    s.box(80, -14, 18, 4, 8, 6, 1)
    for i in range(9):
        x = -6 + i*9
        s.box(x, -10, 8, 7, 12, 52, 3.4)
        s.line([(x + 3.5, 2, 14), (x + 3.5, 2, 54)], DETAIL)
    s.tube([(-10, -4, 13), (80, -4, 13)], 2.6)
    # Valve body, spindle and pipe down to the floor.
    s.tube([(80, -4, 13), (88, -4, 13), (88, -4, -10)], 2.6)
    s.box(84, -8, 9, 8, 8, 8, 1.2)
    s.solid(oval(88, -4, 3, 3, count=24)[:-1], 17, 7, crease=False)
    s.solid(oval(88, -4, 4.6, 4.6, count=36)[:-1], 24, 4, crease=False)
    # The wrench hangs in the plane in front of the valve, its jaw round the hex nut.
    face = left_face(0, 2.5, 0)
    outline = [(81, 15), (81, 7), (84, 7), (84, 11), (92, 11), (92, 7), (95, 7), (95, 15), (91, 17), (91, -30),
               (90, -32), (86, -32), (85, -30), (85, 17)]
    plate(s, face, outline, 1.6, (0, -1, 0), BOLD)
    loop(s, face, [(88 + a, -27 + b) for a, b in oval(0, 0, 1.4, 1.4, count=18)], DETAIL)
