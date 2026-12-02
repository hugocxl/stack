from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, cylinder, rod, top

DESCRIPTION = "A pop-up sprinkler head on a buried supply pipe throws two arcs of water across a lawn bed, and carries a Wi-Fi badge."


def draw(s):
    t = top(s, -90, 60, 0)
    t.plate([(0, 0), (180, 0), (180, 120), (0, 120)], 8)
    for k in range(14):
        t.line([(8 + k*12, 4), (10 + k*12, 10)], GUIDE)
    rod(s, (-90, 20, -4), (0, 20, -4), 4)
    cylinder(s, 0, 20, 0, 10, 10)
    rod(s, (0, 20, 10), (0, 20, 24), 4)
    cylinder(s, 0, 20, 24, 7, 5, BOLD)
    for side_, ink in ((1, BOLD), (-1, EDGE)):
        pts = [(side_*x, 20, 30 + x*.9 - x*x/110) for x in range(4, 104, 4)]
        s.line(pts, ink, dashed=True)
    badge(s, "wifi", 30, 30, 70, 12)
