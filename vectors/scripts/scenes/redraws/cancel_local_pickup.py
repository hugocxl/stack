from scenes.redraws._s1 import badge, locker_bank

DESCRIPTION = "A parcel locker bank stands with one door swung open on an empty compartment, marked by an X badge."


def draw(s):
    locker_bank(s, 0, 0, cols=3, rows=3, open_at=(1, 1))
    badge(s, "x", 92, 2, 72, 11)
