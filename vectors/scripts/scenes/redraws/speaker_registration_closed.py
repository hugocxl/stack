from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, lanyard_badge

DESCRIPTION = "A speaker credential hangs from a lanyard clip, a microphone emblem in its header above name lines, with a lock badge at its lower corner."


def draw(s):
    c = lanyard_badge(s, 0, 0, 0, 66, 96)
    c.rect(25, 58, 16, 18, 8, EDGE)
    c.line(arc_pts(33, 64, 11, 200, 340, 12), EDGE)
    c.line([(33, 53), (33, 49)], EDGE)
    c.rules(10, 38, [46, 34], 7)
    c.rect(10, 8, 46, 10, 2, DETAIL)
    badge(s, "lock", 64, 4, 8, 12)
