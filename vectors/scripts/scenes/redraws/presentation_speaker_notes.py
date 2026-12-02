from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, tube, turned, wedge

DESCRIPTION = "A speaker's lectern holds a page of notes on its sloped top beside a gooseneck microphone, the current note in bold."


def draw(s):
    block(s, -6, -6, 0, 76, 60, 4, 2)
    block(s, 6, 4, 4, 52, 40, 82)
    fr = front(s, 6, 44, 4)
    fr.box(6, 8, 40, 66, 1, DETAIL)
    top = wedge(s, -4, 0, 86, 72, 54, 4, 16)
    top.raise_(-2, 2, 76, 3, 2.5)
    note = top.raise_(12, 10, 40, 40, .6)
    for j in range(5):
        note.line([(5, 34 - j*6), (34 - (j % 2)*8, 34 - j*6)], BOLD if j == 2 else DETAIL)
    tube(s, [(60, 10, 98), (62, 10, 112), (58, 18, 124)], 1.1, EDGE)
    turned(s, [(2.6, 0), (3, 6), (.1, 8)], 58, 18, 122)
