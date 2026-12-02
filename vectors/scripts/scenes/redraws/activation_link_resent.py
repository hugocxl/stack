from scenes.redraws._kit import arrow
from scenes.redraws._s0 import BOLD, EDGE, arc, rods
from scenes.redraws.activation_link_expired import links

DESCRIPTION = "A curved forward arrow sweeps over a pair of interlocked chain links, one upright and one flat."


def draw(s):
    rods(s, links(), 4.2, [EDGE, EDGE])
    path = [(x, -26, z) for x, z in arc(18, 10, 40, 165, 15, 30)]
    arrow(s, path, BOLD, head=8)
