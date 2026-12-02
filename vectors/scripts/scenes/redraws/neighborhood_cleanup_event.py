from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A litter grabber leans on a street bin, its jaws closed on a crumpled scrap of paper above the open lid.'


def draw(s):
    from scenes.redraws._sf import turned
    turned(s, [(.5, 0), (24, 0), (27, 60), (29, 62), (29, 66), (.5, 66)], 0, 0, 0, EDGE, steps=2)
    s.ellipse(0, 0, 66, 25, 25, DETAIL)
    for a in range(-40, 160, 24):
        s.line([(24.3*cos(radians(a)), 24.3*sin(radians(a)), 6), (26.8*cos(radians(a)), 26.8*sin(radians(a)), 56)], GUIDE)
    s.tube([(-30, 20, 0), (32, 20, 112)], 1.8)
    s.tube([(32, 20, 112), (40, 20, 112), (44, 20, 104)], 1.8)
    p = (-28, 22, 4)
    s.tube([(-30, 20, 0), (-34, 22, -2)], 1.2, BOLD)
    s.tube([(-30, 20, 0), (-25, 22, -4)], 1.2, BOLD)
    from scenes.redraws._sf import smooth
    crumple = [(-32, 26, -8), (-26, 30, -3), (-20, 26, -10), (-26, 24, -15), (-34, 24, -14)]
    s.face(crumple, BOLD)
    s.line([(-30, 27, -9), (-25, 27, -10), (-27, 26, -13)], DETAIL)
