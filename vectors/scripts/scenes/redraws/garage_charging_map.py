from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fx, fy, rrect, wheel_x
from scenes.redraws._w1 import lightning

DESCRIPTION = "A garage wall charger is plugged into the one car parked nose-in among three marked bays."


def car(s, x, y):
    """A compact car pointing toward -y, its body along y."""
    for wy in (y + 12, y + 48):
        wheel_x(s, x + 1, wy, 7, 6.6, 3)
    s.box(x, y, 6, 30, 62, 11, 4)
    s.solid([(x + 2, y + 18), (x + 28, y + 18), (x + 28, y + 50), (x + 2, y + 50)], 17, 11,
            top=[(x + 3, y + 25), (x + 27, y + 25), (x + 27, y + 47), (x + 3, y + 47)])
    side = fx(x + 30, y + 62, 6)
    s.line([side(14, 4), side(42, 4)], DETAIL)
    s.line([side(15, 11), side(36, 11)], DETAIL)
    s.line([(x + 2, y + 62, 13), (x + 9, y + 62, 13)], DETAIL)
    s.line([(x + 21, y + 62, 13), (x + 28, y + 62, 13)], DETAIL)
    for wy in (y + 12, y + 48):
        wheel_x(s, x + 33, wy, 7, 6.6, 3)


def draw(s):
    s.box(-4, -46, 0, 128, 6, 58, 1)
    for x in (0, 40, 80, 120):
        s.line([(x, -38, 0), (x, 34, 0)], EDGE)
    for x in (6, 86):
        s.line([(x, 30, 0), (x + 28, 30, 0)], GUIDE, dashed=True)
    s.box(51, -40, 24, 18, 5, 24, 2)
    face = fy(51, -35, 24)
    rrect(s, face, 4, 15, 10, 6, 1, DETAIL)
    lightning(s, 60, -35, 30, 3.6)
    s.tube([(64, -34, 26), (64, -30, 14), (64, -27, 11)], 1.3, BOLD)
    car(s, 45, -28)
