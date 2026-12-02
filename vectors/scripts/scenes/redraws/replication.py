from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import arrow
from scenes.redraws._s2 import drum

DESCRIPTION = "A source database drum copies itself along two ground arrows into two identical drums, the newest copy rimmed in bold."


def draw(s):
    drum(s, 0, 0, 0, 22, 13)
    arrow(s, [(26, 0, 0), (54, 0, 0)], EDGE, head=7)
    arrow(s, [(0, 26, 0), (0, 54, 0)], EDGE, head=7)
    drum(s, 82, 0, 0, 22, 13)
    drum(s, 0, 82, 0, 22, 13, top_ink=BOLD)
