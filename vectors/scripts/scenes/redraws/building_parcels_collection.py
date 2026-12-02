from scenes.redraws._s1 import DETAIL, EDGE, blk, locker_bank, seg, top

DESCRIPTION = "A parcel locker bank has one door swung open on a taped carton waiting in its compartment."


def carton(s, floor, w, d, h):
    x, y, z = floor(3, d - 18)
    blk(s, x, y, z, w - 6, 15, h - 7, 1)
    m = x + (w - 6)/2
    s.line([(m, y, z + h - 7), (m, y + 15, z + h - 7), (m, y + 15, z + h - 12)], DETAIL)


def draw(s):
    locker_bank(s, 0, 0, cols=3, rows=3, open_at=(0, 1), inside=carton)
