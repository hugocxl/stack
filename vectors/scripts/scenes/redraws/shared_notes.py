from geometry import rounded
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, book, profile

DESCRIPTION = "An open lined notebook has a nameplate with two profile seals clipped onto the upper corner of its right page."


def draw(s):
    left, right = book(s, 0, 0, 0, 66, 96, 5)
    for f in (left, right):
        for i in range(9):
            f.line([(6, 84 - i*9), (60, 84 - i*9)], GUIDE)
    left.rules(8, 75, [44, 36, 48], 9, DETAIL)
    plate = right.at(0, 0, 2)
    plate.plate(rounded(20, 70, 46, 22, 3), 2, BOLD)
    profile(plate, 32, 81, 7, BOLD)
    profile(plate, 52, 81, 7, BOLD)
    right.at(0, 0, 0).raised(rounded(40, 86, 10, 12, 2), 4)
