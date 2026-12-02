from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A USB security key is plugged into a desktop hub, its touch pad outlined in bold and its key ring looped through the end.'


def draw(s):
    h = slab(s, 0, 0, 0, 70, 60, 20, 6)
    h.top.circle(35, 30, 6, GUIDE)
    sd = h.side
    for i in range(3):
        sd.rect(8 + i*16, 6, 10, 5, 1, EDGE)
    k = block(s, 70, 30, 6, 70, 18, 10)
    k.top.rect(20, 3, 26, 12, 6, BOLD)
    k.top.circle(33, 9, 3, BOLD)
    k.front.line([(4, 5), (14, 5)], DETAIL)
    s.tube([(140 + 8 + 8*cos(radians(a)), 39 + 8*sin(radians(a)), 11) for a in range(0, 361, 10)], 1.2)
    s.tube([(158 + 7*cos(radians(a)), 39, 11 + 7*sin(radians(a))) for a in range(0, 361, 10)], 1.2)
