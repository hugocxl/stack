from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A pizza on a wooden peel shows toppings slice by slice, with one customised slice lifted and outlined.'


def draw(s):
    s.disk(0, 0, 0, 62, 62, 4)
    s.face([(54, -8, 0), (100, -8, 0), (100, 8, 0), (54, 8, 0)])
    block(s, 62, -6, 0, 40, 12, 4)
    s.disk(0, 0, 4, 54, 54, 3)
    t = top(s, 0, 0, 7)
    t.circle(0, 0, 47, DETAIL)
    for k in range(6):
        a = radians(k*60 + 30)
        if k != 5:
            t.line([(0, 0), (47*cos(a), 47*sin(a))], DETAIL)
    for k, (r, a) in enumerate([(30, 50), (20, 120), (36, 150), (22, 200), (34, 250), (16, 300), (32, 95), (12, 30)]):
        if not -60 < a < 30:
            t.circle(r*cos(radians(a)), r*sin(radians(a)), 4.5, EDGE)
    lift = t.at(10, -4, 6)
    wedge = [(0, 0)] + [(47*cos(radians(a)), 47*sin(radians(a))) for a in range(-30, 31, 6)]
    lift.plate(wedge, 3, BOLD)
    for r, a in ((22, -12), (34, 10), (36, -18)):
        lift.circle(r*cos(radians(a)), r*sin(radians(a)), 3.4, EDGE)
    lift.line([(42*cos(radians(a)), 42*sin(radians(a))) for a in range(-28, 29, 4)], DETAIL)
