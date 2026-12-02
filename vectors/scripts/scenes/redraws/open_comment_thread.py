from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A thick speech bubble stands on the desk with a smaller indented reply standing in front, joined by a bold threaded connector.'


def draw(s):
    b = slab(s, 0, 0, 0, 140, 70, 5, 6)
    post(s, 30, 20, 5, 34, 1.8)
    b1 = front(s, 0, 22, 38)
    b1.plate(bubble_outline(84, 50, left=True, tail=10), 5)
    b1.rules(12, 38, [58, 48, 32], 8)
    post(s, 96, 54, 5, 16, 1.8)
    b.top.line([(30, 50), (30, 26), (96, 26), (96, 16)], BOLD)
    b.top.circle(30, 50, 2.4, BOLD)
    b.top.circle(96, 16, 2.4, BOLD)
    b2 = front(s, 70, 56, 18)
    b2.plate(bubble_outline(62, 34, left=True, tail=7), 4, BOLD)
    b2.rules(10, 24, [40, 28], 7)
