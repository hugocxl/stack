from scenes.redraws._s9 import BOLD
from scenes.redraws.update_paused import software_package

DESCRIPTION = "An open software carton with a code mark on its side has its bold install disc settling back down into it, ready to install."


def draw(s):
    software_package(s, 16, BOLD)
