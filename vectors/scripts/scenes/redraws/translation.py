from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arrow2, top

DESCRIPTION = "A pocket translator lies open on its two-pane screen, lines of text on one side and blocky script on the other, above its swap key."


def draw(s):
    dev = top(s, 0, 150, 0)
    dev.plate(__import__("geometry").rounded(0, 0, 84, 150, 10), 8)
    dev.rect(6, 66, 72, 76, 4, DETAIL)
    dev.line([(42, 70), (42, 138)], DETAIL)
    dev.rules(12, 128, [24, 20, 24, 16, 22, 18], 9, EDGE)
    for j in range(5):
        for i in range(3):
            if (i + j) % 4 != 3:
                dev.rect(49 + i*8.5, 123 - j*11, 6, 6, 1, EDGE)
    swap = dev.key(28, 40, 28, 16, 2.4, 4)
    arrow2(swap, [(34, 51), (50, 51)], BOLD, 3.6)
    arrow2(swap, [(50, 45), (34, 45)], BOLD, 3.6)
    for j in range(2):
        for i in range(4):
            dev.key(8 + i*18, 8 + j*14, 14, 10, 1.6, 2)
