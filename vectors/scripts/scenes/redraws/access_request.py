from scenes.redraws._kit import badge
from scenes.redraws._s0 import key_cabinet

DESCRIPTION = "An open key cabinet holds rows of hanging keys, one hook empty with a plus badge asking for its key."


def draw(s):
    hooks = key_cabinet(s, missing={(1, 1)})
    x, z = hooks[(1, 1)]
    badge(s, "plus", x, 22, z - 14, 8)
