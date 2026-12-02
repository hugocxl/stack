from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An Erlenmeyer flask bubbles beside a small test-tube rack, inviting early testers in under a plus badge.'


def draw(s):
    from scenes.redraws._sf import turned
    turned(s, [(.5, 0), (32, 0), (33, 3), (28, 18), (14, 46), (9, 54), (9, 74), (11, 76), (.5, 76)], 0, 0, 0, EDGE, steps=3)
    s.ellipse(0, 0, 76, 9.6, 9.6, DETAIL)
    s.ellipse(0, 0, 22, 27, 27, BOLD, -60, 150)
    for i in range(4):
        s.ellipse(-6 + i*5, 6 - i*2, 28 + i*6, 2 + (i % 2), 2 + (i % 2), DETAIL)
    for k in (0, 1):
        s.ellipse(0, 0, 10 + k*20, 30 - k*8, 30 - k*8, GUIDE, -40, 100)
    r = block(s, 46, -30, 0, 60, 16, 4)
    for x in (50, 100):
        post(s, x, -22, 4, 26, 1.2)
    block(s, 46, -30, 30, 60, 16, 3)
    for i in range(4):
        x = 56 + i*13
        s.disk(x, -22, 4, 4, 4, 44)
        s.ellipse(x, -22, 20, 4, 4, DETAIL, -60, 150)
    badge(s, "plus", 36, 20, 92, 12)
