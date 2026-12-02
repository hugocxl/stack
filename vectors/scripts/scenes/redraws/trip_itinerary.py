from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, clipboard

DESCRIPTION = "A travel clipboard shows a plane above three waypoints joined by a route line, each with a calendar tab and entry lines."


def draw(s):
    paper = clipboard(s, 0, 0, 0, 86, 116)
    plane = [(12, 0), (4, 2), (-2, 10), (-5, 10), (-2, 2), (-9, 2), (-11, 5), (-13, 5), (-11, 0)]
    plane = plane + [(x, -y) for x, y in reversed(plane[1:-1])]
    paper.loop([(43 + x, 82 + y) for x, y in plane], EDGE)
    paper.line([(14, 70), (14, 22)], DETAIL)
    for i, v in enumerate((70, 46, 22)):
        paper.circle(14, v, 3.4, BOLD if i == 2 else EDGE)
        paper.rect(24, v - 5, 12, 10, 1.5, DETAIL)
        paper.line([(24, v + 2.5), (36, v + 2.5)], DETAIL)
        paper.rules(42, v + 2, [32, 24], 5)
