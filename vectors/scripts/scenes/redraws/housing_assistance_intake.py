from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, post, rrect, seg
from scenes.redraws._sf import left_face, plate

DESCRIPTION = "A take-a-number dispenser on a stand tears off a queue ticket below a now-serving display."


def draw(s):
    s.disk(0, 0, 0, 22, 22, 4)
    post(s, 0, 0, 4, 64, 3)
    # Display on top.
    s.box(-24, -8, 92, 48, 12, 26, 3)
    d = fy(-24, 4, 92)
    rrect(s, d, 6, 6, 36, 14, 2, EDGE)
    for k in range(3):
        seg(s, d, (14 + k*8, 9), (14 + k*8, 17), BOLD)
    # Dispenser body: a red drum-shaped box with the ticket mouth.
    s.box(-16, -10, 64, 32, 22, 28, 6)
    f = fy(-16, 12, 64)
    rrect(s, f, 6, 6, 20, 5, 2, EDGE)
    tick = left_face(-8, 12.5, 48)
    plate(s, tick, [(0, 0), (16, 0), (16, 22), (0, 22)], .4, (0, -1, 0), BOLD)
    for v in (14, 10, 6):
        seg(s, tick, (3, v), (13 if v != 10 else 9, v))
