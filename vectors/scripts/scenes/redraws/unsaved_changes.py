from geometry import BOLD, DETAIL, EDGE, GUIDE, rounded
from scenes.redraws._s9 import rod, top
from scenes.redraws._kit import warning
from scenes.redraws.replace_file_failed import file_page

DESCRIPTION = "A floppy disk lies with its shutter and blank label beside a pencil that has just been writing, and a warning triangle stands in front of it."


def pencil(page):
    """An editing pencil set diagonally across the lower corner of a page."""
    u, v = 26, 14
    cosine, sine = .86, .51

    def point(along, across):
        return (u + along * cosine - across * sine,
                v + along * sine + across * cosine)

    body = [point(a, b) for a, b in [(0, 0), (10, -4), (41, -4), (44, -2),
                                      (44, 2), (41, 4), (10, 4)]]
    page.plate(body, 3)
    for along in (10, 35):
        page.line([point(along, -4), point(along, 4)], EDGE)
    page.line([point(10, 0), point(35, 0)])


def edited_document(s):
    page = file_page(s)
    for z, width in ((49, 21), (37, 33), (26, 16)):
        page.line([(10, z), (10 + width, z)])
    pencil(page)
    return page



def floppy(s, x=0, y=0):
    """A 3.5-inch floppy disk lying flat, its metal shutter and paper label on top."""
    d = top(s, x, y + 90, 0)
    d.plate([(0, 0), (90, 0), (90, 84), (84, 90), (0, 90)], 3.4)
    sh = d.at(0, 0, 0).raised([(22, 64), (68, 64), (68, 90), (22, 90)], .8)
    sh.rect(50, 70, 10, 16, 1, DETAIL)
    lab = d.at(0, 0, 0).raised([(12, 4), (78, 4), (78, 52), (12, 52)], .5)
    lab.rules(18, 42, [54, 54, 54, 54], 8, GUIDE)
    d.rect(4, 4, 5, 6, 1, DETAIL)
    d.rect(81, 4, 5, 6, 1, DETAIL)
    return lab


def draw(s):
    lab = floppy(s)
    lab.line([(18 + k*1.6, 34 + (2 if k % 3 == 0 else -1 if k % 3 == 1 else 0)) for k in range(20)], BOLD)
    rod(s, (54, 18, 6), (110, 18, 6), 3, EDGE)
    rod(s, (110, 18, 6), (116, 18, 6), 3.4, DETAIL)
    s.line([(54, 15, 6), (46, 18, 5), (54, 21, 6)], EDGE)
    warning(s, 112, 96, 0, 34)
