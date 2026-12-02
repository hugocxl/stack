from scenes.redraws._s8 import BOLD, arc_pts, task

DESCRIPTION = "An index task card stands in a desk holder, a bold hooked left arrow printed on its owner row pointing back at the profile."


def draw(s):
    card = task(s, owner=True)
    card.line(arc_pts(76, 22, 8, -90, 90, 14)[::-1] + [(30, 14)][0:0], BOLD)
    card.line([(76, 14), (34, 14)], BOLD)
    card.line([(39, 18), (34, 14), (39, 10)], BOLD)
