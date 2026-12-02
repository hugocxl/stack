from geometry import BOLD, DETAIL, EDGE, rounded
from scenes.redraws._s2 import circle, plate, rrect, side
from scenes.redraws._w5 import coin_stack

DESCRIPTION = "A safe stands with its thick door swung fully open, showing locking bolts and a stack of coins on the shelf inside."


def draw(s):
    s.box(0, -50, 0, 70, 50, 66, 4)
    s.face([(x, 0, z) for x, z in rounded(0, 0, 70, 66, 4)], EDGE,
           openings=[[(x, 0, z) for x, z in rounded(8, 8, 54, 50, 2.5)]])
    s.face([(8, -44, 8), (62, -44, 8), (62, -44, 58), (8, -44, 58)], DETAIL)
    s.face([(8, -44, 30), (62, -44, 30), (62, 0, 30), (8, 0, 30)], DETAIL)
    coin_stack(s, 24, -22, 30, 8, 5)
    coin_stack(s, 44, -16, 30, 8, 3)
    s.box(16, -40, 8, 38, 30, 9, 2, DETAIL)
    s.line([(35, -10, 12), (35, -10, 15)], DETAIL)
    # The door swung open by 90 degrees on its left hinge, its inside face toward +x.
    door = side(2, 56, 4)
    plate(s, door, 0, 0, 54, 58, 8, 3, EDGE)
    rrect(s, door, 7, 7, 40, 44, 2, DETAIL)
    circle(s, door, 27, 29, 9, DETAIL)
    circle(s, door, 27, 29, 3, EDGE)
    for v in (14, 29, 44):
        s.tube([door.at(47, v, -4), door.at(60, v, -4)], 2.2, BOLD)
    for z in (10, 52):
        s.tube([(1, 1, z - 4), (1, 1, z + 4)], 2.4)
