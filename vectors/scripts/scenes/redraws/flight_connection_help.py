from scenes.redraws._s3 import BOLD, DETAIL, EDGE, drum_x, fx, fy, rrect, seg, wheel

DESCRIPTION = "An airliner parked on its gear has a telescoping jet bridge docked at its front door, the bridge's wheeled leg below."


def draw(s):
    z = 34
    # Far wing, engine and tailplane first.
    s.face([(52, -4, z - 4), (64, -4, z - 4), (54, -60, z - 2), (48, -60, z - 2)], EDGE)
    drum_x(s, 46, 64, -26, z - 9, 4.5)
    s.face([(4, -2, z + 2), (12, -2, z + 2), (6, -24, z + 2), (2, -24, z + 2)], EDGE)
    for x, y in ((70, -3), (70, 3), (110, 0)):
        s.line([(x, y, z - 6), (x, y, 4)], EDGE)
        wheel(s, x, y + 3, 4, 4, 2.4)
    drum_x(s, 0, 112, 0, z, 9)
    drum_x(s, 112, 118, 0, z, 7)
    drum_x(s, 118, 121, 0, z, 4.2)
    side = fy(0, 9, z)
    for k in range(16):
        x = 24 + k*5
        s.line([side(x, 2.4), side(x + 2, 2.4)], DETAIL)
    rrect(s, fy(0, 9, z - 9), 104, 6, 5, 4, .8, DETAIL)
    s.face([(0, 0, z + 8), (14, 0, z + 8), (6, 0, z + 28), (0, 0, z + 28)], EDGE)
    # Near wing and engine.
    s.face([(52, 4, z - 4), (64, 4, z - 4), (54, 60, z - 2), (48, 60, z - 2)], EDGE)
    drum_x(s, 46, 64, 26, z - 9, 4.5)
    s.face([(4, 2, z + 2), (12, 2, z + 2), (6, 24, z + 2), (2, 24, z + 2)], EDGE)
    # Jet bridge: a cab at the door and two telescoping tunnels running toward the viewer.
    s.box(92, 9, z - 6, 18, 14, 18, 2, ink=BOLD)
    s.box(94, 23, z - 4, 14, 36, 14, 1)
    s.box(93, 59, z - 5, 16, 40, 16, 1)
    for y in range(27, 57, 6):
        s.line([(108, y, z), (108, y, z + 8)], DETAIL)
    for y in range(63, 97, 6):
        s.line([(109, y, z - 1), (109, y, z + 9)], DETAIL)
    s.box(98, 80, 0, 6, 6, z - 5, .6)
    s.box(94, 76, 0, 14, 14, 3, 1)
    for y in (76, 90):
        wheel(s, 101, y, 4, 4, 2.4)
