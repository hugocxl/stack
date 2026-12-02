from geometry import BOLD, DETAIL
from scenes.redraws._s6 import hourglass

DESCRIPTION = "A database stack of three disks stands beside an hourglass whose sand has fully run out, the pile in bold."


def draw(s):
    for k in range(3):
        s.disk(0, 0, k*22, 32, 32, 18)
        s.line([(0 + 32*__import__("math").cos(a/57.3), 0 + 32*__import__("math").sin(a/57.3), k*22 + 9) for a in range(-45, 136, 10)], DETAIL)
    hourglass(s, 76, 46, 0, 15, 54, sand=False)
    s.line([(76 + 12*__import__("math").cos(a/57.3), 46 + 12*__import__("math").sin(a/57.3), 7) for a in range(-45, 136, 10)], BOLD)
    s.line([(64, 46, 4), (76, 46, 12), (88, 46, 4)], BOLD)
