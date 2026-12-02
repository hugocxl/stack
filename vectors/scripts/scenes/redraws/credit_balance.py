from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, cyl, rod_x, rr, seg, side, slab, squircle, top
from scenes.redraws._sf import coin_stack

DESCRIPTION = "A small safe stands with its heavy door swung open on a shelf of coin stacks and a bundle of notes."


def draw(s):
    W, D, H = 70, 56, 64
    blk(s, 0, 0, 0, W, D, H, 3)
    s.face([(6, D, 6), (W - 6, D, 6), (W - 6, D, H - 6), (6, D, H - 6)], EDGE)
    s.face([(6, 6, 6), (W - 6, 6, 6), (W - 6, 6, H - 6), (6, 6, H - 6)], DETAIL)
    s.face([(6, 6, 6), (6, D, 6), (6, D, H - 6), (6, 6, H - 6)], DETAIL)
    s.face([(6, 6, 6), (W - 6, 6, 6), (W - 6, D, 6), (6, D, 6)], DETAIL)
    blk(s, 6, 6, 32, W - 12, D - 6, 2, .5)
    coin_stack(s, 20, 30, 6, 7, 4)
    coin_stack(s, 40, 32, 6, 7, 3)
    blk(s, 18, 14, 34, 36, 18, 6, 1, BOLD)
    s.line([(36, 14, 40), (36, 32, 40), (36, 32, 34)], BOLD)
    s.face([(0, D, 2), (0, D + 58, 2), (0, D + 58, H - 2), (0, D, H - 2)], EDGE)
    s.line([(-4, D, H - 2), (-4, D + 58, H - 2), (-4, D + 58, 2)], DETAIL)
    door = side(0, D + 58, 2)
    rr(s, door, 6, 6, 46, H - 16, 2, DETAIL)
    for v in (14, 30, 46):
        rod_x(s, -3, 0.5, D + 2, v, 2.4)
    circ(s, door, 30, (H - 4)/2, 6, EDGE)
