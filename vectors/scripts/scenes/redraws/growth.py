from scenes.redraws._s3 import BOLD, DETAIL, EDGE, smooth, turned
from scenes.redraws._sf import left_face, plate

DESCRIPTION = "Three potted plants stand in a row on a tray, each taller and leafier than the last."


def plant(s, x, y, h, leaves, ink=EDGE):
    turned(s, [(9, 0), (12, 20), (13, 21), (13, 24)], x, y, 4)
    s.line([(x, y, 24), (x, y, 24 + h)], ink)
    at = left_face(0, y, 0)
    for k in range(leaves):
        z = 30 + k*(h - 10)/max(leaves, 1)
        side = 1 if k % 2 else -1
        leaf = smooth([(x, z), (x + side*6, z + 6), (x + side*14, z + 6), (x + side*8, z + 1)], 4, closed=True)
        plate(s, at, leaf, .6, (0, -1, 0), ink)


def draw(s):
    s.box(-16, -16, 0, 130, 32, 4, 2)
    plant(s, 0, 0, 14, 2)
    plant(s, 48, 0, 32, 4)
    plant(s, 96, 0, 54, 6, BOLD)
