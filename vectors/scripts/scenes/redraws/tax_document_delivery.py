from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, envelope, envelope_front, lean

DESCRIPTION = "A tax form with a treasury emblem and a boxed currency field stands out of an open mailing envelope."


def draw(s):
    envelope(s, 0, 0, 0, 120, 76)
    f = lean(s, 14, 50, 2, 10)
    f.plate([(0, 0), (92, 0), (92, 100), (0, 100)], .8)
    f.loop([(8, 80), (30, 80), (19, 88)], EDGE)
    for x in (11, 17, 23, 29):
        f.line([(x, 70), (x, 78)], EDGE)
    f.line([(8, 69), (30, 69)], EDGE)
    f.rect(52, 70, 32, 18, 2, BOLD)
    f.line([(68, 73), (68, 85)], BOLD)
    f.line([(64, 82), (72, 82), (64, 77), (72, 77)], BOLD)
    f.rules(8, 58, [76, 60, 70, 50], 7, DETAIL)
    envelope_front(s, 0, 0, 0, 120, 76)
