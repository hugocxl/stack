from scenes.redraws._s4 import *

DESCRIPTION = "A closed parcel locker bank shows one door's access window counting down on a small timer screen beside the keypad."


def draw(s):
    f = locker_bank(s, 0, 0, 3, 3, bold_cell=(2, 0))
    clock_face(s, f, 113, 82, 7, 90, 300, BOLD)
