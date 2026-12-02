from scenes.redraws._s3 import BOLD, DETAIL, EDGE, panel, rrect, seg, tilt

DESCRIPTION = "A newspaper display stand holds rows of folded papers below one broadsheet raised on the top ledge."


def paper(s, at, w, h, ink=EDGE, big=False):
    s.face([at(u, v) for u, v in [(0, 0), (w, 0), (w, h), (0, h)]], ink)
    seg(s, at, (4, h - 5), (w - 4, h - 5), ink if big else DETAIL)
    if big:
        rrect(s, at, 4, h*.34, w*.45, h*.4, .8, DETAIL)
        for v in (h*.66, h*.56, h*.46, h*.36):
            seg(s, at, (w*.54, v), (w - 4, v))
        for v in (h*.24, h*.15):
            seg(s, at, (4, v), (w - 4, v))
    else:
        for v in (h*.55, h*.4):
            seg(s, at, (4, v), (w*.6, v))


def draw(s):
    for x in (0, 92):
        s.box(x, 0, 0, 4, 36, 70, 1)
    for k, (y, z) in enumerate(((26, 8), (16, 30))):
        shelf = tilt(4, y + 10, z, 62)
        panel(s, shelf, 88, 22, 1.6, 1, back=(0, -1, -1))
        s.box(4, y + 8, z - 1, 88, 3, 3, .5)
        for x in (8, 36, 64):
            paper(s, tilt(x, y + 8, z + 2, 62), 24, 18)
    shelf = tilt(4, 10, 54, 62)
    panel(s, shelf, 88, 16, 1.6, 1, back=(0, -1, -1))
    s.box(4, 8, 53, 88, 3, 3, .5)
    paper(s, tilt(22, 8, 56, 72), 52, 40, BOLD, big=True)
