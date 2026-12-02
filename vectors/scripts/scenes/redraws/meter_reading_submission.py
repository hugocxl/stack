from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A wall utility meter shows three register dials behind its round window, fed by two pipes, under an outbound arrow badge.'


def draw(s):
    for x in (20, 46):
        s.tube([(x, 20, 0), (x, 20, 18)], 3.2)
    b = block(s, 0, 0, 18, 66, 28, 70)
    b.front.rect(4, 4, 58, 62, 2, DETAIL)
    b.front.rect(14, 8, 38, 6, 1, DETAIL)
    for x in (20, 46):
        cyl(s, x, 20, 12, 4.6, 6)
    w = b.front.at(33, 42)
    w.raised(circ(0, 0, 21), 3)
    g = w.at(0, 0, 3)
    g.circle(0, 0, 17, DETAIL)
    for i, x in enumerate((-9, 0, 9)):
        g.circle(x, 3, 4, EDGE)
        a = radians(90 - i*70)
        g.line([(x, 3), (x + 3*cos(a), 3 + 3*sin(a))], BOLD)
    g.rect(-9, -11, 18, 6, 1, DETAIL)
    for k in range(1, 4):
        g.line([(-9 + k*4.5, -11), (-9 + k*4.5, -5)], DETAIL)
    badge(s, "arrow", 62, 32, 88, 11)
