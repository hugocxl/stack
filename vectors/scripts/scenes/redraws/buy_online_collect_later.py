from scenes.redraws._s1 import DETAIL, badge, blk, locker_bank

DESCRIPTION = "A parcel locker bank holds an order behind one open door, with a clock badge for a later pickup."


def carton(s, floor, w, d, h):
    x, y, z = floor(3, d - 18)
    blk(s, x, y, z, w - 6, 15, h - 7, 1)
    m = x + (w - 6)/2
    s.line([(m, y, z + h - 7), (m, y + 15, z + h - 7), (m, y + 15, z + h - 12)], DETAIL)


def draw(s):
    locker_bank(s, 0, 0, cols=3, rows=3, open_at=(1, 0), inside=carton)
    badge(s, "clock", 92, 2, 72, 11)
