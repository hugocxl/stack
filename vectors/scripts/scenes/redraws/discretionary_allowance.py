from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import glyph
from scenes.redraws._s2 import circle, front, leaning, line, plate, rrect

DESCRIPTION = "An open budget envelope stands upright with banknotes rising from it and a star sticker on its front."


def draw(s):
    w, h = 96, 58
    # Back panel of the envelope with its flap leaning back, open.
    plate(s, front(0, -6, 0), 0, 0, w, h, 1.2, 2, EDGE)
    flap = leaning(0, -7.2, h, -28)
    s.face([flap.at(0, 0), flap.at(w, 0), flap.at(w/2 + 10, 26), flap.at(w/2 - 10, 26)], EDGE)
    # Banknotes rising out of the pocket.
    for i, (x, rise) in enumerate(((8, 26), (18, 34))):
        note = front(x, -4 + i*1.8, 14)
        plate(s, note, 0, 0, 70, h - 14 + rise - 20, .8, 1, BOLD if i else EDGE)
        top = h - 14 + rise - 20
        rrect(s, note, 4, top - 18, 62, 14, 1, DETAIL)
        circle(s, note, 35, top - 11, 4.5, DETAIL)
    # Front pocket with its folded seams and the star sticker.
    pocket = front(0, 0, 0)
    plate(s, pocket, 0, 0, w, h - 18, 1.2, 2, EDGE)
    line(s, pocket, [(2, h - 20), (w/2, 16), (w - 2, h - 20)])
    line(s, pocket, [(2, 2), (w/2 - 12, 18)])
    line(s, pocket, [(w - 2, 2), (w/2 + 12, 18)])
    sticker = front(w - 34, .2, 6)
    plate(s, sticker, 0, 0, 24, 14, .4, 2, EDGE)
    glyph(s, "star", w - 22, .7, 13, 5, BOLD)
