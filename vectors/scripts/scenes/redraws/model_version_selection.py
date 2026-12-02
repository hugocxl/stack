from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A two-slot model cartridge bay holds one revision, while the selected revision slides out with its contacts showing and a check on its label.'


def draw(s):
    b = block(s, 0, 0, 0, 120, 70, 52)
    for j in range(2):
        b.front.rect(6, 6 + j*22, 108, 18, 2, EDGE)
    b.front.rect(10, 31, 100, 10, 1.5, DETAIL)
    b.front.circle(104, 14, 2, DETAIL)
    b.side.slots(10, 10, 14, 30, 3.4)
    c = block(s, 8, 70, 8, 104, 46, 12, BOLD)
    c.front.slots(8, 3, 26, 5, 3.4)
    lab = c.top.at(8, 8)
    lab.rect(0, 0, 58, 30, 2, EDGE)
    lab.rules(6, 22, [30, 22], 6)
    lab.circle(76, 15, 9, BOLD)
    tick(lab, 72, 11, 8, BOLD)
