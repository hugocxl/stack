from scenes.redraws._kit import warning
from scenes.redraws._s3 import file_folder

DESCRIPTION = "A manila folder stuffed with a thick block of papers bulges open, beside a warning triangle."


def draw(s):
    file_folder(s, sheets=9, gap=3.4)
    warning(s, 96, 30, 0, 26)
