from geometry import EDGE, rounded
from scenes.redraws._kit import badge
from scenes.redraws._w3 import Surface, pen_on
from scenes.redraws._s1 import BOLD, DETAIL, notepad, pencil, rr, seg

DESCRIPTION = "A pencil rests across a spiral notepad's freshly written lines under a check badge for saved changes."


def edit_marks(page, scale=1):
    page.rules(11 * scale, 65 * scale, [27 * scale], ink=EDGE)
    page.rules(11 * scale, 53 * scale, [n * scale for n in (48, 42, 36, 45, 30)],
               gap=8 * scale)
    pen_on(page, 31 * scale, 22 * scale, 43 * scale, pencil=True)


def edited_document(s):
    """Draw the edited page on its inclined backing."""
    pad = Surface(s, (0, 34, 0), rise=(-.67, .74), back=(0, -.74, -.67))
    pad.plate(rounded(0, 0, 78, 84, 4), 7)
    page = Surface(s, pad.point(3, 4, -.8), rise=pad.rise, back=pad.back)
    page.plate(rounded(0, 0, 72, 77, 3), 1.4)
    edit_marks(page)
    return page



def pad(s, written=True):
    """The shared notepad and the pencil lying across it; a blank page shows torn stubs."""
    page = notepad(s, 0, 0)
    if written:
        for k, w in enumerate((30, 44, 38, 46, 26, 40)):
            seg(s, page, [(8, 18 + k*8), (8 + w, 18 + k*8)], EDGE if k == 0 else DETAIL)
    else:
        seg(s, page, [(3, 10)] + [(3 + k*2.7, 10 + (1.2 if k % 2 else -.6)) for k in range(1, 20)] + [(57, 10)], DETAIL)
    pencil(s, (48, 64, 5.6), (76, 30, 5.6))
    return page


def draw(s):
    pad(s)
    badge(s, "check", 62, 80, 14, 12)
