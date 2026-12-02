from geometry import rounded
from scenes.redraws._w4 import front_surface
from scenes.redraws._kit import arrow
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fx, fy, panel, rrect
from scenes.redraws._sf import left_face, plate, right_face

DESCRIPTION = "An open door in a wall leads onto a gangway that bridges across a gap to a separate landing."


# Shared with other figures.
def browser(s, width, height, *, angle=-25, lean=.18, depth=6):
    """Draw a browser window with a shared chrome rail and return its surface."""
    window = front_surface(s, z=depth, angle=angle, lean=lean)
    window.slab(rounded(0, 0, width, height, 5), depth)
    window.rows(0, height - 13, (width,), ink=EDGE)
    for x in (9, 16, 23):
        window.oval(x, height - 6.5, 1.2, 1.2, EDGE)
    return window


def draw(s):
    # The wall with its door opening, facing +y.
    plate(s, left_face(0, 0, 0),
          [(0, 0), (22, 0), (22, 52), (46, 52), (46, 0), (80, 0), (80, 74), (0, 74)], 8, (0, -1, 0))
    s.box(22, -8, 0, 24, 8, .8, .3, ink=DETAIL)
    # The door swings out square to the wall.
    door = right_face(46, 24, 0)
    panel(s, door, 24, 52, 2, 1, back=(-1, 0, 0))
    s.box(44, 4, 24, 2, 2, 4, .4, ink=DETAIL)
    rrect(s, fx(46, 24, 0), 4, 6, 16, 40, 1, DETAIL)
    # A deck in front of the door, a gap, and the gangway onto a separate landing.
    s.box(14, 0, -6, 40, 20, 6, 1)
    s.box(14, 44, -6, 40, 26, 6, 1)
    s.box(24, 18, -1, 20, 28, 2, .8, ink=BOLD)
    for y in (24, 30, 36):
        s.line([(25, y, 1), (43, y, 1)], DETAIL)
    arrow(s, [(34, 50, 0), (34, 64, 0)], EDGE, 5)
