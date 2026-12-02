from scenes.redraws._s4 import *
from scenes.redraws._w3 import Surface

DESCRIPTION = "A parcel locker bank has one door swung open on a parcel waiting for its booked pickup time."


def pickup_locker(s, *, collection=False):
    """A parcel locker bank (kept for other figures); with `collection`, one door stands open on a parcel."""
    def parcel(s, x, y, z, w, d):
        s.box(x + 2, y + 2, z, w - 4, d - 4, 16, 1.5)
    return locker_bank(s, 0, 0, 3, 3, open_cell=(1, 1) if collection else None, contents=parcel)


def draw(s):
    def parcel(s, x, y, z, w, d):
        s.box(x + 1, y + 2, z, w - 2, d - 4, 18, 1.5, BOLD)
        s.line([(x + w/2, y + 2, z + 18), (x + w/2, y + d - 2, z + 18)], DETAIL)
    locker_bank(s, 0, 0, 3, 3, open_cell=(1, 1), contents=parcel)
    clock_face(s, F(130, 44, 0), 0, 70, 10, 90, 0, BOLD) if False else None
