from scenes.redraws._s1 import BOLD, DETAIL, EDGE, loupe, open_book, seg, top

DESCRIPTION = "A magnifier lies on an open book over a bracketed citation marker in its text."


def draw(s):
    left, right = open_book(s, 0, 0, 0, 120, 80)
    for k in range(9):
        w = (46, 40, 48, 30, 44, 38, 46, 34, 20)[k]
        seg(s, left, [(7, 10 + k*7), (7 + w, 10 + k*7)])
    for k in range(6):
        seg(s, right, [(6, 10 + k*7), (6 + (44, 40, 46, 26, 42, 36)[k], 10 + k*7)])
    seg(s, right, [(26, 31), (24, 31), (24, 37), (26, 37)], BOLD)
    seg(s, right, [(34, 31), (36, 31), (36, 37), (34, 37)], BOLD)
    for k in range(3):
        seg(s, right, [(6, 60 + k*5), (40 - k*8, 60 + k*5)], DETAIL)
    lens = top(60, 0, 9)
    loupe(s, lens, 30, 34, 15, EDGE, handle=(1, 1))
