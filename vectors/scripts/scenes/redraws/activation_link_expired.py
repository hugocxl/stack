from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, EDGE, arc, rods

DESCRIPTION = "Two interlocked chain links, one upright and one lying flat, carry a clock badge on the outer link."


def links():
    """An upright link and a flat link threaded through it, as a real chain alternates them."""
    upright = [(x, 0, z) for x, z in arc(14, 0, 14, -90, 90, 14) + arc(-14, 0, 14, 90, 270, 14)]
    flat = [(x, y, 0) for x, y in arc(50, 0, 14, -90, 90, 14) + arc(22, 0, 14, 90, 270, 14)]
    return [upright + upright[:1], flat + flat[:1]]


def draw(s):
    rods(s, links(), 4.2, [EDGE, BOLD])
    badge(s, "clock", 70, 2, 24, 12)
