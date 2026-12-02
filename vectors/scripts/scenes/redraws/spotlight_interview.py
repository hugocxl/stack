from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, ring_plate, rod, front, turned

DESCRIPTION = "A studio microphone with a ribbed capsule sits in a shock-mount ring on a round weighted desk base."


def draw(s):
    turned(s, [(30, 0), (30, 5), (24, 8), (4, 9), (3, 50), (.01, 50)], 0, 0, 0)
    rod(s, (0, 0, 50), (0, 0, 60), 4)
    ring_plate(front(s, 0, 0, 92), 0, 0, 26, 3, 4)
    turned(s, [(.01, 0), (13, 4), (16, 16), (16, 52), (13, 60), (.01, 64)], 0, 0, 60, BOLD)
    for z in range(76, 118, 5):
        s.ellipse(0, 0, z, 15.8, 15.8, DETAIL, -45, 135)
    s.ellipse(0, 0, 72, 16, 16, EDGE, -45, 135)
