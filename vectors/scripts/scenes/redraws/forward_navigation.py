from scenes.redraws._s3 import BOLD, DETAIL, EDGE, loop, oval, plate, post
from scenes.redraws._sf import left_face

DESCRIPTION = "A signpost on a weighted base carries one bold arrow board pointing forward and a smaller board below."


def draw(s):
    s.disk(0, 0, 0, 20, 20, 5)
    s.disk(0, 0, 5, 14, 14, 3)
    post(s, 0, 0, 8, 110, 3.2)
    s.disk(0, 0, 118, 4.4, 4.4, 3)
    big = left_face(-10, 3.4, 82)
    shape = [(0, 0), (70, 0), (86, 14), (70, 28), (0, 28)]
    plate(s, big, shape, 3, (0, -1, 0), BOLD)
    loop(s, big, [(4, 4), (68, 4), (80, 14), (68, 24), (4, 24)], DETAIL)
    s.line([big(14, 14), big(60, 14)], BOLD)
    s.line([big(52, 20), big(60, 14), big(52, 8)], BOLD)
    small = left_face(-50, 3.4, 52)
    plate(s, small, [(0, 10), (12, 0), (52, 0), (52, 20), (12, 20)], 3, (0, -1, 0))
    loop(s, small, [(5, 10), (14, 4), (48, 4), (48, 16), (14, 16)], DETAIL)
    for z in (100, 70):
        s.box(-3.6, -3.6, z, 7.2, 7.2, 4, 1)
