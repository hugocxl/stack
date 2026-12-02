from scenes.redraws._kit import badge
from scenes.redraws._s3 import file_folder

DESCRIPTION = "A manila folder stands open with its papers showing, beside an x badge."


def draw(s):
    file_folder(s)
    badge(s, "x", 84, 14, 12, 12)
