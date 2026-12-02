from scenes.redraws._s4 import *

DESCRIPTION = "A chain of three links lies beside its exact copy, the fresh copy drawn bold."


def draw(s):
    chain(s, 0, 0, 0, 3, 44, 22, 3.2)
    chain(s, 14, 48, 0, 3, 44, 22, 3.2, [BOLD, BOLD, BOLD])
