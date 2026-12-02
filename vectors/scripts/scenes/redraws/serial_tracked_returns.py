from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import line, plate, rrect, side
from scenes.redraws._s7 import carton

DESCRIPTION = "A handheld scanner aims at the serial barcode label on the side of a returned carton, with a return badge on its top."


def draw(s):
    f = carton(s, 0, 0, 0, 70, 54, 48)
    sd = side(70, 54, 0)
    plate(s, sd, 8, 10, 30, 20, .4, 1, EDGE)
    for k in range(12):
        line(s, side(70.5, 54, 0), [(11 + k*2.1, 14), (11 + k*2.1, 26)], BOLD if k % 3 else EDGE)
    # Handheld scanner: grip and head, held off the carton's side.
    s.box(116, 76, 0, 10, 10, 30, 3)
    s.box(108, 72, 28, 22, 18, 10, 3)
    s.line([(108, 80, 33), (70.5, 34, 20)], BOLD)
    badge(s, "back", 30, 28, 64, 12)
