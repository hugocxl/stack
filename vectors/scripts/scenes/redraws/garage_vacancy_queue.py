from geometry import BOLD, DETAIL, rounded
from scenes.redraws._kit import badge

DESCRIPTION = "A garage entrance barrier holds its striped boom down across the lane beside a parking sign with a clock badge."


def parking_letter(s, transform):
    stroke = [(-5, -12), (-5, 12), (2, 12), (6, 10), (8, 7),
              (8, 3), (6, 0), (2, -2), (-5, -2)]
    s.line([transform(x, z) for x, z in stroke], BOLD)


def post(s, x, y, h, *, width=4):
    s.box(x - width / 2, y - width / 2, 0, width, width, h, 1)
    s.box(x - width, y - width, 0, width * 2, width * 2, 2.5, 1)


def draw(s):
    """A barrier gate at a garage entrance: the boom is down while cars queue, a P sign beside it."""
    from scenes.redraws._s3 import EDGE, fy, rrect, seg
    # Ticket column and barrier housing.
    s.box(0, 0, 0, 22, 18, 46, 2)
    f = fy(0, 18, 0)
    rrect(s, f, 4, 26, 14, 12, 1.5, DETAIL)
    rrect(s, f, 6, 16, 10, 3, 1, EDGE)
    s.box(-2, -2, 46, 26, 22, 3, 1)
    s.box(34, 0, 0, 20, 18, 40, 2)
    # The boom arm lies down across the lane along +y.
    s.box(40, 18, 30, 8, 96, 4, 2, ink=BOLD)
    for k in range(5):
        s.line([(48, 26 + k*20, 30.5), (48, 34 + k*20, 33.5)], DETAIL)
    s.box(40, 108, 0, 8, 6, 28, 1)
    # The P sign on its post, set back.
    post(s, 90, -10, 70)
    s.box(76, -12, 70, 30, 4, 30, 2)
    parking_letter(s, lambda x, z: (91 + x*.8, -8, 85 + z*.8))
    badge(s, "clock", 108, -6, 96, 10)
