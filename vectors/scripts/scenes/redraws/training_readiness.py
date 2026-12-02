from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, front, rod

DESCRIPTION = "A dumbbell rests in the two cradles of a low weight rack, ready for training, with a check badge."


def draw(s):
    s.box(0, 0, 0, 110, 44, 16, 3)
    face = front(s, 0, 44, 0)
    face.rect(6, 4, 98, 8, 2, DETAIL)
    for x in (22, 76):
        s.box(x, 12, 16, 12, 20, 8, 1.5)
    y, z = 22, 40
    rod(s, (12, y, z), (98, y, z), 3.2)
    for a, b, r, ink in ((14, 24, 16, BOLD), (86, 96, 16, BOLD), (24, 30, 12, EDGE), (80, 86, 12, EDGE)):
        rod(s, (a, y, z), (b, y, z), r, ink)
    badge(s, "check", 132, 30, 26, 12)
