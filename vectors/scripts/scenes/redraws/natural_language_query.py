from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A smart speaker with a glowing top ring answers a raised question bubble standing beside it, its reply row attached below.'


def draw(s):
    from scenes.redraws._sf import turned, question
    turned(s, [(.5, 0), (24, 0), (26, 4), (26, 70), (24, 74), (.5, 74)], 0, 0, 0, EDGE, steps=3)
    for j in range(9):
        z = 10 + j*6
        for a in range(-40, 150, 22):
            s.line([(26.2*cos(radians(a + (j % 2)*11)), 26.2*sin(radians(a + (j % 2)*11)), z), (26.2*cos(radians(a + (j % 2)*11)), 26.2*sin(radians(a + (j % 2)*11)), z + .6)], DETAIL)
    s.ellipse(0, 0, 74, 18, 18, BOLD)
    s.ellipse(0, 0, 74, 8, 8, DETAIL)
    bf = front(s, 34, 30, 50)
    bf.plate(bubble_outline(56, 34, left=True, tail=9), 3, BOLD)
    question(s, lambda u, v: bf.p(28 + u, 17 + v), 10)
    rf = front(s, 40, 32, 22)
    rf.plate(rr(56, 16, 5), 2.4)
    rf.rules(8, 8, [30], 5)
    rf.circle(46, 8, 3, DETAIL)
