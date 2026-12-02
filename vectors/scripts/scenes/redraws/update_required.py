from scenes.redraws._kit import warning
from scenes.redraws.update_paused import software_package

DESCRIPTION = "An open software carton with a code mark on its side holds an install disc half lifted out, with a warning triangle at its right corner."


def draw(s):
    software_package(s)
    warning(s, 104, 60, 0, 34)
