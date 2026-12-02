from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, rods, sphere, tube

DESCRIPTION = "Beads sit spaced along a timeline rod between two end posts, one bead lifted out of its place above the gap."


def draw(s):
    for x in (0, 150):
        s.box(x - 6, -8, 0, 12, 16, 26, 2)
    tube(s, [(0, 0, 18), (150, 0, 18)], 1.4)
    for k, x in enumerate((18, 34, 50, 82, 98, 114, 132)):
        sphere(s, x, 0, 18, 6.5)
    s.line([(66, 0, 25), (66, 0, 44)], GUIDE, dashed=True)
    sphere(s, 66, 0, 52, 7.5, BOLD)
