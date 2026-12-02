from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD
from scenes.redraws.update_paused import software_package

DESCRIPTION = "An open software carton with a code mark on its side has its install disc seated bold inside, and a check badge at its front-right corner."


def draw(s):
    software_package(s, 4, BOLD)
    badge(s, "check", 100, 56, 30, 13)
