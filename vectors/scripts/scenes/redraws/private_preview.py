from geometry import EDGE, rounded
from scenes.redraws._kit import badge
from scenes.redraws._w4 import Surface, front_surface, landscape, upright

def browser_window(s, angle):
    upright(s, rounded(0, 0, 98, 66, 5), 10, 9, angle=angle)
    view = front_surface(s, angle=angle, y=10)
    view.line([(0, 53), (98, 53)], EDGE)
    for u in (10, 16, 22):
        view.oval(u, 60, 1.3, 1.3, EDGE)
    return view


# Redrawn as a true isometric drawing.
from geometry import BOLD
from scenes.redraws._s6 import badge, turned

DESCRIPTION = "Two brass stanchions hold a velvet rope closed across an invite-only entrance, beside a lock badge."


def post(s, x, y):
    turned(s, [(14, 0), (14, 3), (10, 5), (4, 6), (3, 8), (3, 60), (5, 62), (5.4, 66), (3.4, 70), (.1, 71)], x, y, 0)


def draw(s):
    post(s, 0, 0)
    post(s, 90, 0)
    pts = [(3 + 84*t, 0, 58 - 22*(4*t*(1 - t))) for t in [i/20 for i in range(21)]]
    s.tube(pts, 3, BOLD)
    badge(s, "lock", 60, 40, 20, 13)
