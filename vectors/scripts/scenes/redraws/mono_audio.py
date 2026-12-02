from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A single loudspeaker cabinet shows one woofer cone and tweeter, fed by one cable carrying one signal.'


def draw(s):
    b = block(s, 0, 0, 0, 72, 60, 112)
    f = b.front
    cone = f.at(36, 40)
    cone.raised(circ(0, 0, 26), 2.5)
    c2 = cone.at(0, 0, 2.5)
    c2.circle(0, 0, 21, DETAIL)
    c2.circle(0, 0, 12, DETAIL)
    c2.circle(0, 0, 6, BOLD)
    tw = f.at(36, 88)
    tw.raised(circ(0, 0, 11), 2)
    tw.at(0, 0, 2).circle(0, 0, 5, DETAIL)
    f.rect(30, 6, 12, 4, 1.5, DETAIL)
    s.tube([(36, 60, 2), (36, 90, 2), (110, 90, 2)], 1.8)
    s.tube([(110, 90, 2), (122, 90, 2)], 3)
