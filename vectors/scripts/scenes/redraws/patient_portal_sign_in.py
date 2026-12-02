from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A desktop display shows a patient portal: a medical cross above two credential fields and a bold sign-in arrow button.'


def draw(s):
    sc, (w, h) = monitor(s, 0, 0, 0, 132, 86)
    p = sc.raised(rr(64, h - 12, 4, (w - 64)/2, 6), 2)
    x0 = (w - 64)/2
    cross(p, w/2, h - 18, 14, BOLD)
    p.rect(x0 + 8, 34, 48, 8, 2, EDGE)
    p.circle(x0 + 13, 38, 1.6, DETAIL)
    p.rect(x0 + 8, 22, 48, 8, 2, EDGE)
    for k in range(4):
        p.circle(x0 + 14 + k*5, 26, 1, DETAIL)
    b = p.raised(rr(24, 8, 4, w/2 - 12, 10), 1.6, BOLD)
    b.line([(w/2 - 5, 14), (w/2 + 5, 14)], BOLD)
    b.line([(w/2 + 2, 16.5), (w/2 + 5, 14), (w/2 + 2, 11.5)], BOLD)
