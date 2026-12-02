from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, seg

DESCRIPTION = "A steelyard parcel scale holds a light parcel, its counterweight sitting just short of a marked notch with one more item raised above."


def draw(s):
    s.box(0, 0, 0, 150, 40, 6, 2)
    s.box(10, 14, 6, 10, 12, 84, 1)
    # The beam along x with notches and a marked threshold.
    s.box(6, 16, 86, 140, 8, 6, 1)
    f = fy(6, 24, 86)
    for k in range(1, 23):
        seg(s, f, (8 + k*6, 6), (8 + k*6, 3 if k % 4 else 1))
    s.box(104, 24, 92, 4, .6, 8, .3, ink=BOLD)
    s.box(84, 14, 78, 12, 12, 18, 2)
    s.line([(90, 26, 80), (90, 26, 88)], DETAIL)
    # Hanger and platform with the parcel.
    for y in (16, 24):
        s.line([(30, y, 86), (24, y - 8, 46)], DETAIL)
        s.line([(30, y, 86), (56, y + 8, 46)], DETAIL)
    s.box(18, 4, 42, 44, 32, 4, 1.5)
    s.box(26, 10, 46, 26, 20, 16, 1)
    s.line([(26, 20, 62), (52, 20, 62), (52, 20, 46)], DETAIL)
    s.line([(39, 30, 62), (39, 30, 46)], DETAIL)
    s.line([(39, 20, 64), (39, 20, 72)], GUIDE, dashed=True)
    s.box(32, 14, 74, 14, 12, 10, 1, ink=BOLD)
