from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, clipboard, top

DESCRIPTION = "A rental pickup clipboard shows a car pictogram above three empty checkboxes, a car key fob lying in front of it."


def draw(s):
    paper = clipboard(s, 0, 0, 0, 86, 112)
    car = [(12, 78), (14, 86), (24, 86), (30, 92), (54, 92), (62, 86), (72, 84), (74, 78)]
    paper.line(car + [(12, 78)], EDGE)
    paper.circle(26, 78, 4, EDGE)
    paper.circle(60, 78, 4, EDGE)
    paper.line([(32, 86), (36, 90), (52, 90), (56, 86), (32, 86)], DETAIL)
    for v in (58, 40, 22):
        paper.rect(10, v - 5, 10, 10, 2, EDGE)
        paper.rules(26, v + 2, [40, 28], 5)
    fob = top(s, 30, 52, 0)
    fob.plate(__import__("geometry").rounded(0, 0, 18, 30, 7), 6, BOLD)
    fob.circle(9, 20, 3.2, DETAIL)
    fob.circle(9, 10, 3.2, DETAIL)
    fob.loop(__import__("scenes.redraws._s9", fromlist=["arc_pts"]).arc_pts(9, 34, 6, 0, 360, 24), EDGE)
