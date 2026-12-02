from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A parcel scale weighs an oversized box beside a small standard box, three coins stacked before the large box and one before the small.'


def draw(s):
    from scenes.redraws._sf import coin_stack
    slab(s, 0, 0, 0, 90, 80, 6, 4)
    block(s, 70, 0, 6, 16, 12, 56).front.rect(2, 36, 12, 14, 1.5, EDGE)
    big = block(s, 8, 12, 6, 64, 58, 46, BOLD)
    big.top.line([(32, 0), (32, 58)], DETAIL)
    big.front.rect(6, 8, 18, 12, 1, DETAIL)
    sm = block(s, 112, 30, 0, 30, 28, 22)
    sm.top.line([(15, 0), (15, 28)], DETAIL)
    coin_stack(s, 40, 100, 0, 9, 3, 3.6)
    coin_stack(s, 128, 76, 0, 9, 1, 3.6)
