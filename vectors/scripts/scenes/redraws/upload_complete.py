from geometry import rounded
from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, cloud_outline, front

DESCRIPTION = "A thick cloud with a raised upload arrow has its progress track filled to the end, with a check badge."


def cloud(s, progress, state):
    face = front(s, 0, 0, 0)
    face.plate(cloud_outline(130, 76), 18)
    arrow = face.at(0, 0, 0)
    arrow.raised([(58, 22), (72, 22), (72, 40), (80, 40), (65, 56), (50, 40), (58, 40)], 3)
    face.rect(24, 9, 82, 6, 3, DETAIL)
    if progress:
        face.at(0, 0, 0).raised(rounded(24, 9, 82*progress, 6, 3), 1.4, BOLD)
    if state:
        badge(s, state, 120, 4, 64, 13)
    return face


def draw(s):
    cloud(s, 1, "check")
