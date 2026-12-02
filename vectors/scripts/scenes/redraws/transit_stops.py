from scenes.redraws._s9 import BOLD, DETAIL, EDGE, front, rod

DESCRIPTION = "A bus-stop sign on a post shows a bus above a route strip with three stops, a timetable case mounted below."


def draw(s):
    s.box(-14, -14, 0, 28, 28, 4, 4)
    rod(s, (0, 0, 4), (0, 0, 126), 2.6)
    sign = front(s, -30, 3, 86)
    sign.plate([(0, 0), (60, 0), (60, 46), (0, 46)], 3)
    sign.rect(3, 3, 54, 40, 2, DETAIL)
    bus = sign.at(0, 0, 0)
    bus.raised(__import__("geometry").rounded(16, 20, 28, 18, 3), 1.2, BOLD)
    b = bus.at(0, 0, 1.2)
    b.rect(19, 29, 22, 6, 1, DETAIL)
    b.circle(22, 20, 2.4, EDGE)
    b.circle(38, 20, 2.4, EDGE)
    sign.line([(8, 10), (52, 10)], EDGE)
    for x in (12, 30, 48):
        sign.circle(x, 10, 2.2, BOLD if x == 30 else EDGE)
    case = front(s, -14, 3, 44)
    case.plate([(0, 0), (28, 0), (28, 34), (0, 34)], 4)
    case.rules(4, 28, [20, 16, 20, 14, 18], 5)
