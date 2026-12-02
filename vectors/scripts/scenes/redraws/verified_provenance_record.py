from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod, top

DESCRIPTION = "A taped shipping carton carries a provenance certificate tag tied to its side, the tag's source line bold beside a check badge."


def draw(s):
    s.box(0, 0, 0, 90, 70, 60, 1.5)
    s.line([(45, 0, 60), (45, 70, 60)], DETAIL)
    front(s, 0, 70, 0).line([(45, 60), (45, 48)], DETAIL)
    face = front(s, 0, 70, 0)
    face.rect(10, 10, 26, 14, 1.5, DETAIL)
    s.line([(90, 50, 46), (92, 56, 30), (96, 62, 20)], EDGE)
    tag = front(s, 70, 96, 2)
    tag.plate([(0, 0), (56, 0), (56, 34), (6, 34), (0, 28)], 1.2)
    tag.circle(6, 26, 2, DETAIL)
    tag.rect(14, 18, 10, 10, 1.5, EDGE)
    tag.line([(30, 24), (50, 24)], BOLD)
    tag.rules(14, 10, [36, 28], 5)
    badge(s, "check", 132, 96, 22, 11)
