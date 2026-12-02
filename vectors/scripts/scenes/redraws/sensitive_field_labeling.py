from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import front, line, plate
from scenes.redraws.sensitive_field_access import deposit_box

DESCRIPTION = "A long safe-deposit box with a masked field of dots on its label slot has a bold classification tag tied to its handle."


def draw(s):
    deposit_box(s)
    s.line([(129, 54, 15), (129, 62, 4), (126, 70, 1.2)], DETAIL)
    from scenes.redraws._s2 import ground
    tag = ground(114, 96, 0)
    outline = [(0, 0), (22, 0), (22, 18), (14, 24), (8, 24), (0, 18)]
    from scenes.redraws._s2 import slab, circle
    slab(s, tag, outline, 1.2, BOLD)
    circle(s, tag, 11, 20, 1.6, EDGE)
    for v in (11, 6):
        line(s, tag, [(4, v), (18, v)], EDGE)
