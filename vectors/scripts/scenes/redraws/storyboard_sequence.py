from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front

DESCRIPTION = "Three storyboard boards stand side by side on a ledge, showing a ball rising, reaching its apex and landing back on the ground."


def draw(s):
    s.box(-6, -14, 0, 190, 20, 6, 3)
    for i, z in enumerate((18, 40, 8)):
        b = front(s, i*62, 2, 6)
        b.plate([(0, 0), (56, 0), (56, 66), (0, 66)], 3, BOLD if i == 1 else EDGE)
        b.rect(4, 14, 48, 48, 1.5, DETAIL)
        b.line([(4, 22), (52, 22)], GUIDE)
        b.circle(28, 22 + z*.7 + 6, 6, BOLD if i == 1 else EDGE)
        b.rules(6, 8, [30], 0, GUIDE)
