from scenes.redraws._s1 import BOLD, DETAIL, EDGE, GUIDE, baseplate, brick

DESCRIPTION = "A baseplate has one open slot filled by a dashed placeholder brick until the real part arrives."


def draw(s):
    baseplate(s, 0, 0, 8, 6, skip={(i, j) for i in (3, 4, 5) for j in (2, 3)})
    brick(s, 0, 0, 3.2, 3, 2)
    brick(s, 48, 32, 3.2, 2, 2)
    brick(s, 0, 32, 3.2, 2, 2)
    x, y, z, w, d, h = 24, 16, 3.2, 24, 16, 9.6
    near = [(x, y + d, z + h), (x + w, y + d, z + h), (x + w, y, z + h), (x, y, z + h), (x, y + d, z + h)]
    s.line(near, BOLD, dashed=True)
    s.line([(x, y + d, z), (x + w, y + d, z), (x + w, y, z)], BOLD, dashed=True)
    for px, py in ((x, y + d), (x + w, y + d), (x + w, y)):
        s.line([(px, py, z), (px, py, z + h)], BOLD, dashed=True)
