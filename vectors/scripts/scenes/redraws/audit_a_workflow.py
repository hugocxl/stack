from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, loop, tube

DESCRIPTION = "A stylus traces the path between four stations through a clear sheet laid over a process board."


def draw(s):
    s.box(0, 0, 0, 130, 92, 6, 5)
    s.line([(26, 22, 6), (26, 66, 6), (98, 66, 6), (98, 30, 6)], DETAIL)
    for x, y in ((18, 14), (18, 58), (90, 22), (90, 58)):
        s.box(x, y, 6, 16, 16, 9, 3)
    sheet = [(8, 6, 17), (122, 6, 17), (122, 86, 17), (8, 86, 17)]
    s.line(loop(sheet), EDGE)
    for x, y in ((8, 6), (122, 6), (8, 86)):
        s.line([(x, y, 6), (x, y, 17)], GUIDE)
    s.line([(26, 22, 17), (26, 66, 17), (66, 66, 17)], BOLD)
    tube(s, [(66, 66, 17), (70, 60, 25)], 1.1)
    tube(s, [(69, 61.5, 23), (96, 22, 72)], 3.4)
