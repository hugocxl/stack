from math import cos, radians, sin

from scenes.redraws._kit import coin
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, oval

DESCRIPTION = "A hotel pool corner has a chrome ladder into the water and a wall clock on a post showing its opening hours."


def draw(s):
    # Pool basin cut into a deck.
    s.box(0, 0, 0, 140, 90, 8, 2)
    s.line([(14, 14, 8), (126, 14, 8), (126, 76, 8), (14, 76, 8), (14, 14, 8)], EDGE)
    s.line([(14, 14, 8), (14, 14, 1)], DETAIL)
    s.line([(14, 14, 1), (126, 14, 1)], DETAIL)
    for x in range(30, 120, 16):
        s.line([(x, 20, 4), (x + 8, 20, 4)], DETAIL)
    # Ladder: two rails curving over the edge on the +y wall, rungs between.
    for x in (60, 76):
        s.tube([(x, 12, 0), (x, 12, 24), (x, 8, 28), (x, 4, 24), (x, 4, 8)], 1.4)
    for z in (6, 12, 18):
        s.line([(60, 14, z), (76, 14, z)], EDGE)
    # The clock on a post.
    s.tube([(6, 6, 8), (6, 6, 74)], 2)
    coin(s, 6, 10, 92, 18, depth=4)
    face = lambda u, v: (6 + u, 10.02, 92 + v)
    for k in range(12):
        a = radians(90 - k*30)
        s.line([face(14*cos(a), 14*sin(a)), face(16*cos(a), 16*sin(a))], DETAIL)
    s.line([face(0, 0), face(0, 12)], BOLD)
    s.line([face(0, 0), face(8, -4)], BOLD)
