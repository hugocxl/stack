from scenes.redraws._s1 import BOLD, DETAIL, EDGE, circ, open_book, pencil, seg

DESCRIPTION = "An open logbook lists release entries along a dotted timeline, its newest entry marked, with a ribbon and a pen."


def draw(s):
    left, right = open_book(s, 0, 0, 0, 120, 78)
    seg(s, left, [(10, 10), (10, 70)], DETAIL)
    for k, v in enumerate((14, 34, 54)):
        circ(s, left, 10, v, 2.2, BOLD if k == 0 else EDGE)
        seg(s, left, [(17, v), (44, v)], BOLD if k == 0 else EDGE)
        seg(s, left, [(17, v + 6), (50, v + 6)])
        seg(s, left, [(17, v + 11), (40, v + 11)])
    for k in range(9):
        seg(s, right, [(8, 12 + k*7), (8 + (44, 36, 48, 30)[k % 4], 12 + k*7)])
    s.face([(64, 78, 1.6), (68, 78, 1.6), (68, 92, 0), (66, 89, 0), (64, 92, 0)], EDGE)
    pencil(s, (98, 96, 1), (132, 70, 1), 2)
