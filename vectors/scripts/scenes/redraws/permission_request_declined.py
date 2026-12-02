from scenes.redraws.permission_requested import reader
from scenes.redraws._s6 import door

DESCRIPTION = "A closed door has an access reader beside it whose display shows a bold X, the request declined."


def draw(s):
    door(s, 0, 4, 0, 44, 80, 5)
    reader(s, "x")
