from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A flared notification bell has its clapper stilled and one bold diagonal bar laid across its face.'


def draw(s):
    notif_bell(s, clapper=False)
    f = front(s, -40, 44, 10)
    f.plate([(0, 4), (4, 0), (84, 66), (80, 70)], 3, BOLD)
