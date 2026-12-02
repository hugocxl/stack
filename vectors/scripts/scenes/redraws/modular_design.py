from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Interlocking studded module bricks build up a structure, with one module lifted above its matching open socket.'


def draw(s):
    def brick(x, y, z, w, d, ink=EDGE):
        b = block(s, x, y, z, w, d, 14, ink)
        for i in range(int(w//14)):
            for j in range(int(d//14)):
                cyl(s, x + 7 + i*14, y + 7 + j*14, z + 14, 4, 3.4, ink, None)
        return b
    brick(0, 0, 0, 84, 56)
    brick(0, 0, 14, 42, 56)
    brick(42, 0, 14, 42, 28)
    brick(0, 0, 28, 42, 28)
    s.line([(42, 28, 28), (84, 28, 28), (84, 56, 28)], GUIDE) if False else None
    brick(56, 30, 52, 28, 28, BOLD)
    for x, y in ((49, 35), (63, 35), (49, 49), (63, 49)):
        pass
