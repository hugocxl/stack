from shapely.geometry import LineString

from geometry import knockout_layer, project, rounded
from scenes.redraws._kit import _screen, _strokes, badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, top

DESCRIPTION = "A tapered undo keycap with a curved back arrow sits in a keyboard row, a slash badge on its upper edge."


def strike(s, center, radius):
    """Interrupt lines underneath the shared slash so the mark reads cleanly (used by unsynchronized-edit)."""
    for stroke in _strokes("slash", radius):
        path = [_screen(*center, u, v) for u, v in stroke]
        s.layers.append(knockout_layer(LineString([project(point) for point in path]).buffer(.01)))
        s.line(path, BOLD)


def keycap(s, x, y, size, h, ink=EDGE):
    s.solid(rounded(x, y, size, size, 4), 0, h, top=rounded(x + 5, y + 4, size - 10, size - 10, 4), ink=ink)
    return top(s, x + 5, y + size - 6, h)


def draw(s):
    s.box(-6, -6, -6, 168, 64, 6, 4)
    for x in (0, 108):
        keycap(s, x, 0, 50, 14, EDGE)
    face = keycap(s, 54, 0, 50, 18, BOLD)
    pts = arc_pts(20, 19, 13, -90, 160, 28)
    face.line(pts, BOLD)
    tip = pts[-1]
    face.line([(tip[0] + 6, tip[1] + 1.5), tip, (tip[0] + 2.5, tip[1] - 6)], BOLD)
    badge(s, "slash", 104, 2, 30, 10)
