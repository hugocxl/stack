from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A wireless router with three antennas has its network cable lying unplugged in front and its link light dark, under an X badge.'


def draw(s):
    b = slab(s, 0, 0, 0, 120, 70, 18, 8)
    for x in (18, 60, 102):
        s.tube([(x, 6, 18), (x, 6, 70)], 2.4)
    b.top.slots(30, 30, 18, 20, 3.4)
    f = b.front
    for i in range(5):
        f.circle(14 + i*10, 9, 1.6, DETAIL)
    f.circle(94, 9, 2.4, BOLD)
    f.line([(91.5, 6.5), (96.5, 11.5)], BOLD)
    sd = b.side
    for i in range(3):
        sd.rect(10 + i*14, 5, 9, 7, 1, EDGE)
    s.tube([(150, 30, 3), (140, 34, 3), (130, 52, 3), (120, 90, 3)], 2)
    block(s, 140, 24, 0, 16, 10, 7)
    badge(s, "x", 112, 76, 64, 12)
