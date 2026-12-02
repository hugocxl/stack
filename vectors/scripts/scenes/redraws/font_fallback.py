from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fz, seg

DESCRIPTION = "A composing stick holds a line of metal sorts with a gap, a substitute sort lowered into place from above."


def sort(s, x, y, z, w, ink=EDGE, nick=True):
    s.box(x, y, z, w, 12, 22, .4, ink=ink)
    if nick:
        s.line([(x + .6, y + 12, z + 6), (x + w - .6, y + 12, z + 6)], DETAIL)
    top = fz(x, y, z + 22)
    s.line([top(w*.2, 3), top(w*.5, 9), top(w*.8, 3)], ink if ink == BOLD else DETAIL)


def draw(s):
    s.box(-6, -4, 0, 130, 24, 3, .8)
    s.box(-6, -4, 3, 130, 3, 24, .6)
    s.box(-6, -1, 3, 5, 21, 18, .6)
    x = 0
    for k, w in enumerate((10, 8, 12, 9, 0, 11, 10, 8, 12)):
        if w == 0:
            s.line([(x, 0, 3), (x + 10, 0, 3), (x + 10, 12, 3), (x, 12, 3), (x, 0, 3)], GUIDE, dashed=True)
            gap = x
            x += 11
            continue
        sort(s, x, 0, 3, w)
        x += w + 1
    s.box(x + 2, -1, 3, 5, 21, 18, .6)
    s.line([(gap + 5, 6, 30), (gap + 5, 6, 38)], GUIDE, dashed=True)
    sort(s, gap, 0, 42, 10, BOLD)
