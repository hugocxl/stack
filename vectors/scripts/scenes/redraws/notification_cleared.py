from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A flared notification bell with banded body and clapper carries a minus badge on its lower-right rim.'


def draw(s):
    notif_bell(s)
    badge(s, "minus", 34, 34, 18, 12)
