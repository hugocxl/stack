from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE, rounded

DESCRIPTION = "A wheeled collection bin with its lid flipped open and a bottle inside displays a large three-arrow recycling symbol."


def recycling_mark(s, x, y, z, size):
    """Print the three chasing arrows on the front of the bin."""
    arrow = [(-.52, .08), (-.12, .78), (.12, .78), (.42, .26), (.53, .33),
             (.55, -.02), (.24, .16), (.32, .21), (.03, .65), (-.03, .65), (-.4, .01)]
    for rotation in (0, 120, 240):
        c, d = cos(radians(rotation)), sin(radians(rotation))
        s.line([(x + (c * a - d * b) * size, y, z + (d * a + c * b) * size)
                for a, b in arrow + arrow[:1]], BOLD)


def bin_body(s):
    s.solid(rounded(-23, -17, 46, 35, 2), 0, 55, rounded(-27, -20, 54, 41, 3))
    recycling_mark(s, 0, 20, 27, 21)


def draw(s):
    for x in (-18, 18):
        s.face([(x, -24 + 7*cos(radians(a)), 7 + 7*sin(radians(a))) for a in range(0, 360, 12)], EDGE)
    s.tube([(-21, -24, 7), (21, -24, 7)], 1.4, DETAIL)
    bin_body(s)
    for z in (6, 48):
        s.line([(-23, 18 + (z - 6)*.07, z), (23, 18 + (z - 6)*.07, z)], DETAIL)
    # Lid hinged at the back, lifted open, with a bottle inside the opening.
    s.disk(4, -2, 55, 4, 4, 14, DETAIL)
    s.disk(4, -2, 69, 2, 2, 6, DETAIL)
    a = radians(70)
    hinge_y, hinge_z = -20, 55
    lid = [(-29, hinge_y, hinge_z), (29, hinge_y, hinge_z),
           (29, hinge_y - 45*cos(a), hinge_z + 45*sin(a)), (-29, hinge_y - 45*cos(a), hinge_z + 45*sin(a))]
    s.face(lid, EDGE)
    s.face([(29, hinge_y, hinge_z), (29, hinge_y - 45*cos(a), hinge_z + 45*sin(a)),
            (29, hinge_y - 45*cos(a) + 5*sin(a), hinge_z + 45*sin(a) + 5*cos(a) - 5),
            (29, hinge_y + 3, hinge_z + 2)], EDGE)
    s.tube([(-10, -25, 58), (10, -25, 58)], 1.4, EDGE)
