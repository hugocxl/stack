from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, hanging_key, key_cabinet

DESCRIPTION = "A key is lifted off its hook in an open key cabinet, held out in front with a check badge."


def draw(s):
    hooks = key_cabinet(s, missing={(1, 1)})
    x, z = hooks[(1, 1)]
    hanging_key(s, x + 52, 34, z - 6, BOLD, 1.8)
    badge(s, "check", x + 66, 38, z - 2, 8)
