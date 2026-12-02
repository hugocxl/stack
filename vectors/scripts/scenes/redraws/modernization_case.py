from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A legacy server rack with stacked drive bays has one new, slimmer module sliding in, under an upward arrow badge.'


def draw(s):
    b = block(s, 0, 0, 0, 70, 60, 126)
    f = b.front
    for i in range(8):
        if i == 5:
            continue
        y = 8 + i*14.5
        f.rect(5, y, 60, 12, 1.2, EDGE)
        f.slots(10, y + 3, 9, 6, 3)
        f.circle(56, y + 6, 1.4, DETAIL)
        f.circle(60, y + 6, 1.4, DETAIL)
    b.side.slots(10, 12, 12, 100, 3.6)
    m = block(s, 6, 40, 8 + 5*14.5 + 1, 58, 40, 10, BOLD)
    m.front.rect(4, 3, 30, 4, 1, DETAIL)
    m.front.circle(52, 5, 1.6, EDGE)
    for k in range(5):
        m.top.line([(6 + k*10, 30), (6 + k*10, 36)], DETAIL)
    badge(s, "up", 64, 62, 132, 12)
