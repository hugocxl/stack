from scenes.redraws._s5 import *  # noqa: F401,F403
from geometry import EDGE, rounded
from scenes.redraws._kit import badge
from scenes.redraws._w3 import Surface
from scenes.redraws.introduction_buddy import avatar

DESCRIPTION = "A laptop plays a mentor's introduction video, a raised play button over the portrait and a progress bar beneath."


def draw(s):
    sc, (w, h) = laptop(s, 0, 0, 0, 130, 86)
    sc.rect(4, 14, w - 8, h - 20, 2, DETAIL)
    head_mark(sc, w/2, 28, 40, DETAIL)
    p = sc.raised(circ(w/2, h/2 + 6, 11), 2, BOLD)
    p.glyph("play", w/2 + 1, h/2 + 6, 6.5, BOLD)
    sc.line([(6, 7), (w - 6, 7)], DETAIL)
    sc.line([(6, 7), (40, 7)], EDGE)
    sc.circle(40, 7, 2, EDGE)


# Shared with other figures.
def mentor_card(s):
    """Return the printed display and draw the mentor profile above its footer."""
    face = Surface(s, (0, 0, 0), rise=(-.20, .98), back=(0, -.98, -.20))
    face.plate(rounded(0, 0, 88, 67, 6), 8)
    face.rect(6, 13, 76, 48, 4, EDGE)
    avatar(face, 44, 37, 43)
    return face
