from scenes.redraws._s9 import BOLD, DETAIL, EDGE, front

DESCRIPTION = "A pegboard holds a hammer, a screwdriver and a wrench, and the wrench is lifted forward off its hook."


def draw(s):
    board = front(s, 0, 0, 0)
    board.plate([(0, 0), (130, 0), (130, 96), (0, 96)], 4)
    for i in range(12):
        for j in range(8):
            board.circle(7 + i*10.5, 8 + j*11.5, .7, DETAIL)
    hammer = board.at(0, 0, 0)
    hammer.raised([(18, 14), (26, 14), (26, 64), (18, 64)], 3)
    hammer.at(0, 0, 3).raised([(8, 62), (36, 62), (36, 76), (12, 76), (8, 72)], 3)
    driver = board.at(0, 0, 0)
    driver.raised([(56, 30), (60, 30), (60, 56), (56, 56)], 2)
    driver.raised([(52, 56), (64, 56), (64, 84), (52, 84)], 5)
    wrench = board.at(0, 0, 14)
    outline = [(96, 14), (104, 14), (104, 64), (112, 70), (110, 84), (104, 78), (96, 78), (90, 84), (88, 70), (96, 64)]
    wrench.plate(outline, 3, BOLD)
    wrench.circle(100, 22, 2.6, DETAIL)
