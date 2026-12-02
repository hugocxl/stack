from scenes.redraws._kit import badge
from scenes.redraws._s3 import file_folder

DESCRIPTION = "A manila folder stands open with its papers showing, beside a download badge."


def draw(s):
    file_folder(s)
    badge(s, "down", 84, 14, 12, 12)
