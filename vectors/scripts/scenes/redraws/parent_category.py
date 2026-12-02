from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A small file folder stands in front of the large parent folder it belongs to, under an upward badge.'


def draw(s):
    big = front(s, 0, 0, 0)
    big.plate([(0, 0), (120, 0), (120, 80), (54, 80), (50, 88), (8, 88), (4, 80), (0, 80)], 8)
    big.rect(6, 6, 108, 68, 2, GUIDE)
    small = front(s, 40, 30, 0)
    small.plate([(0, 0), (64, 0), (64, 42), (30, 42), (27, 48), (5, 48), (2, 42), (0, 42)], 6, BOLD)
    small.rect(5, 5, 54, 32, 2, GUIDE)
    small.rules(8, 28, [26, 18], 5)
    badge(s, "up", 110, 38, 52, 11)
