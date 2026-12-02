from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, accordion, arc_pts

DESCRIPTION = "An open ring binder shows a transcript with a clock above a timestamp column aligned with four lines of dialogue."


def draw(s):
    s.box(-6, -6, 0, 162, 112, 4, 3)
    (left, right), _ = accordion(s, 0, 0, 4, 2, 75, 100, 4)
    for v in (20, 50, 80):
        s.line([left.p(75, v, 0)] + [left.p(75 + 6*__import__("math").cos(__import__("math").radians(a)), v, 6*__import__("math").sin(__import__("math").radians(a))) for a in range(180, -1, -15)], EDGE)
    left.rules(10, 86, [50, 40, 54, 30, 46, 50, 36, 44], 9, GUIDE)
    right.circle(16, 84, 7, EDGE)
    right.line([(16, 89), (16, 84), (19.5, 82)], EDGE)
    for i in range(4):
        v = 64 - i*14
        right.rect(8, v - 3, 16, 6, 1.5, BOLD if i == 1 else DETAIL)
        right.rules(30, v + 2, [36, 26], 5, EDGE if i == 1 else DETAIL)
