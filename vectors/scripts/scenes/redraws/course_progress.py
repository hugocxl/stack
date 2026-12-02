from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, front, rr, seg, side, top
from scenes.redraws.course_catalog import mortarboard

DESCRIPTION = "A closed course book lies flat with its ribbon bookmark hanging out at the halfway point of its pages."


def draw(s):
    blk(s, 0, 0, 0, 72, 96, 14, 2)
    pages = side(72, 94, 0)
    fr = front(0, 96, 0)
    for z in range(3, 12, 2):
        seg(s, pages, [(2, z), (92, z)], DETAIL)
        seg(s, fr, [(2, z), (70, z)], DETAIL)
    cover = top(0, 0, 14)
    rr(s, cover, 6, 6, 60, 84, 2, DETAIL)
    mortarboard(s, cover, 36, 34, 1, EDGE)
    seg(s, cover, [(18, 60), (54, 60)], EDGE)
    seg(s, cover, [(24, 68), (48, 68)], DETAIL)
    s.face([(72.1, 46, 0), (72.1, 52, 0), (72.1, 52, 7), (72.1, 46, 7)], BOLD)
    s.face([(72, 46, 0), (86, 46, 0), (83, 49, 0), (86, 52, 0), (72, 52, 0)], BOLD)
