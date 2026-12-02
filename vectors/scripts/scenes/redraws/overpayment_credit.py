from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An open billfold holds a banknote behind a short stack of coins, a plus badge on its top edge for the credit returned.'


def draw(s):
    from scenes.redraws._sf import coin_stack
    b = slab(s, 0, 0, 0, 110, 70, 5, 6)
    lid = lean(s, 0, 0, 5, 18)
    lid.plate(rr(110, 60, 6), 4)
    lid.rect(6, 6, 98, 48, 5, GUIDE)
    n = front(s, 10, 22, 5)
    n.plate(rr(88, 42, 1), .6)
    n.rect(4, 4, 80, 34, 1, DETAIL)
    n.circle(44, 21, 9, EDGE)
    coin_mark(n, 44, 21, 5, EDGE)
    pk = front(s, 0, 70, 0)
    pk.plate(rr(110, 30, 4), 3)
    pk.line([(6, 22), (104, 22)], DETAIL)
    for x, c in ((32, 4), (54, 6)):
        coin_stack(s, x, 54, 0, 11, c, 3.4)
    s.disk(54, 54, 20.4, 11, 11, 3.4, BOLD)
    badge(s, "plus", 96, 30, 66, 11)
