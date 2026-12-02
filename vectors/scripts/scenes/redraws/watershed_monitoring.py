from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod

DESCRIPTION = "A graduated staff gauge stands in calm water beside a solar-powered logger on a post, the water line bold on the gauge."


def draw(s):
    for r, ink in ((70, GUIDE), (52, DETAIL), (34, DETAIL)):
        s.ellipse(0, 0, 0, r*1.2, r, ink)
    s.box(-4, -4, -20, 10, 4, 120, .5)
    g = front(s, -4, 0, -20)
    for k in range(24):
        z = 8 + k*4.6
        g.line([(0, z), (6 if k % 5 == 0 else 3.5, z)], DETAIL)
    g.line([(-6, 20), (16, 20)], BOLD)
    rod(s, (60, -30, 0), (60, -30, 90), 2.4)
    s.box(50, -24, 50, 20, 14, 26, 2)
    front(s, 50, -10, 50).circle(10, 18, 2, DETAIL)
    pan = front(s, 44, -36, 92)
    pan.plate([(0, 0), (32, 0), (32, 22), (0, 22)], 2)
    pan.grid(2, 2, 28, 18, 4, 3, GUIDE)
    s.line([(60, -10, 56), (40, 0, 30), (4, 0, 30)], DETAIL)
