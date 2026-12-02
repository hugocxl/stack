from geometry import BOLD, DETAIL, EDGE, GUIDE

DESCRIPTION = "Solid renewal bars climb along a plinth and continue as dashed forecast outlines, a bold rod tracing the trend across both."


def ghost(s, x, y, z, w, d, h):
    for px, py in ((x, y + d), (x + w, y + d), (x + w, y)):
        s.line([(px, py, z), (px, py, z + h)], GUIDE, True)
    s.line([(x, y + d, z + h), (x + w, y + d, z + h), (x + w, y, z + h), (x, y, z + h), (x, y + d, z + h)], DETAIL, True)
    s.line([(x, y + d, z), (x + w, y + d, z), (x + w, y, z)], GUIDE, True)


def draw(s):
    s.box(-4, -4, 0, 152, 28, 5, 3)
    heights = (18, 24, 22, 31, 36, 42, 46, 52, 58)
    for i, h in enumerate(heights):
        x = 4 + i*16
        if i < 5:
            s.box(x, 4, 5, 10, 12, h, 1.5, EDGE)
        else:
            ghost(s, x, 4, 5, 10, 12, h)
    s.line([(4 + 4*16 + 13, 2, 5.02), (4 + 4*16 + 13, 22, 5.02)], EDGE)
    s.tube([(4, 10, 24), (148, 10, 70)], 1, BOLD)
