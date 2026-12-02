from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A passkey fob with a fingerprint pad hangs on a ring beside its member card, a return-arrow badge recovering it.'


def draw(s):
    c = top(s, 0, 70, 0)
    cc = c.raised(rr(86, 56, 5), 2)
    cc.rect(8, 20, 22, 28, 3, DETAIL)
    avatar(cc, 19, 26, 18, EDGE)
    cc.rules(38, 44, [36, 26], 6)
    f = top(s, 70, 110, 0)
    fb = f.raised(rr(40, 64, 16), 10, BOLD)
    for r in (4, 7, 10, 13):
        fb.line([(20 + r*cos(radians(a)), 22 + r*1.1*sin(radians(a))) for a in range(200, 521, 12)], DETAIL)
    fb.circle(20, 52, 4, EDGE)
    s.tube([(90 + 9*cos(radians(a)), 46 - 9 + 9*sin(radians(a)), 6) for a in range(0, 361, 10)], 1.2)
    badge(s, "refresh", 120, 70, 26, 11)
