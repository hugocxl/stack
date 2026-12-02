from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "A panel instrument's needle swings past the marked pass threshold on its semicircular score scale."


def draw(s):
    b = block(s, 0, 0, 0, 110, 40, 74)
    f = b.front
    f.rect(5, 5, 100, 64, 3, DETAIL)
    cx, cy = 55, 22
    for i, a in enumerate(range(180, -1, -15)):
        r0 = 34 if i % 2 else 31
        f.line([(cx + 38*cos(radians(a)), cy + 38*sin(radians(a))), (cx + r0*cos(radians(a)), cy + r0*sin(radians(a)))], DETAIL)
    f.line([(cx + 40*cos(radians(a)), cy + 40*sin(radians(a))) for a in range(180, -1, -5)], EDGE)
    f.line([(cx + 44*cos(radians(60)), cy + 44*sin(radians(60))), (cx + 27*cos(radians(60)), cy + 27*sin(radians(60)))], EDGE)
    f.line([(cx + 40*cos(radians(a)), cy + 40*sin(radians(a))) for a in range(60, -1, -5)], BOLD)
    n = f.at(0, 0, 1.5)
    n.line([(cx, cy), (cx + 33*cos(radians(40)), cy + 33*sin(radians(40)))], BOLD)
    n.circle(cx, cy, 3.2, BOLD)
    for x in (16, 94):
        f.circle(x, 12, 2, DETAIL)
    b.top.slots(10, 14, 10, 12, 4)
