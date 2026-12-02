from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, ring_plate, rod, turned

DESCRIPTION = "A studio condenser microphone hangs in its shock-mount ring on a short stand behind a round pop filter, with a play badge."


def draw(s):
    turned(s, [(26, 0), (26, 4), (6, 6), (3, 8), (3, 50), (.01, 50)], 0, 0, 0)
    ring = front(s, 0, 0, 92)
    ring_plate(ring, 0, 0, 28, 3, 4)
    rod(s, (0, 0, 50), (0, 0, 64), 3)
    turned(s, [(.01, 0), (12, 4), (14, 14), (14, 46), (12, 52), (.01, 56)], 0, 0, 64)
    for z in (100, 106, 112):
        s.ellipse(0, 0, z, 13.6, 13.6, DETAIL, -45, 135)
    s.ellipse(0, 0, 92, 14, 14, BOLD, -45, 135)
    filt = front(s, 0, 40, 92)
    ring_plate(filt, 0, 0, 24, 3, 2)
    rod(s, (-24, 20, 92), (-24, 40, 92), 1.2)
    badge(s, "play", 40, 4, 30, 12)
