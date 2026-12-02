from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk
from scenes.redraws._sf import open_carton

DESCRIPTION = "One open shipping carton holds three smaller order boxes packed together for a single delivery."


def draw(s):
    front_walls = open_carton(s, 0, 0, 0, 80, 56, 36)
    blk(s, 4, 4, 0, 30, 24, 30, 1)
    s.line([(19, 4, 30), (19, 28, 30), (19, 28, 24)], DETAIL)
    blk(s, 38, 6, 0, 36, 22, 26, 1)
    blk(s, 10, 32, 0, 40, 20, 42, 1, BOLD)
    s.line([(30, 32, 42), (30, 52, 42), (30, 52, 36)], DETAIL)
    blk(s, 54, 32, 0, 22, 20, 22, 1)
    front_walls()
