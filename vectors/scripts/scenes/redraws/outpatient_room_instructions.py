from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A freestanding clinic wayfinding sign on two posts pairs a medical cross and a room field with a bold right arrow.'


def draw(s):
    f = signpost(s, 0, 0, 0, 110, 56, 60, poles=2)
    f.raised(rr(30, 30, 4, 8, 13), 2).at(0, 0, 0)
    cross(f.at(0, 0, 2), 23, 28, 20, BOLD)
    f.rect(46, 30, 34, 14, 2, EDGE)
    f.line([(50, 37), (72, 37)], DETAIL)
    f.rules(46, 20, [30, 20], 6)
    f.line([(84, 24), (100, 24)], BOLD)
    f.line([(94, 30), (100, 24), (94, 18)], BOLD)
