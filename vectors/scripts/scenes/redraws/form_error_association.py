from scenes.redraws._kit import warning
from scenes.redraws._s3 import BOLD, drop_box

DESCRIPTION = "A steel form drop box holds a form with one line marked bold, a warning triangle beside it."


def draw(s):
    drop_box(s, line_ink=BOLD)
    warning(s, 68, 46, 38, 24)
