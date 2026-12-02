from scenes.redraws._s8 import BOLD, task

DESCRIPTION = "An index task card stands in a desk holder with its checkbox ticked bold, and a check badge at its status corner."


def draw(s):
    task(s, "check", checked=True, check_ink=BOLD)
