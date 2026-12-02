from scenes.redraws._s3 import BOLD, DETAIL, EDGE, coins, fz, seg, tray

DESCRIPTION = "A coin tray splits one total into three separate coin stacks of different heights."


def draw(s):
    tray(s, 0, 0, 0, 104, 44, 6, 2.5, 3)
    s.line([(36, 3, 6), (36, 41, 6)], DETAIL)
    s.line([(70, 3, 6), (70, 41, 6)], DETAIL)
    coins(s, 18, 22, 1.5, 11, 12)
    coins(s, 53, 22, 1.5, 11, 7, ink=BOLD)
    coins(s, 87, 22, 1.5, 11, 3)
