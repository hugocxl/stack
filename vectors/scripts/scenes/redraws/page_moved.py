from scenes.redraws._s5 import *  # noqa: F401,F403
from shapely.geometry import Polygon
from shapely.ops import unary_union
from geometry import BOLD, DETAIL, EDGE, oval, project, rounded
from scenes.redraws._kit import _screen, _strokes, arrow

DESCRIPTION = 'A road barrier blocks the old way while a detour sign on its post points around it with a bold bent arrow.'


def draw(s):
    for x in (0, 110):
        slab(s, x - 6, 36, 0, 14, 20, 4, 2)
        post(s, x + 1, 46, 4, 44, 2)
    bar = front(s, -8, 50, 34)
    bar.plate(rr(126, 14, 2), 4)
    for k in range(6):
        bar.line([(8 + k*20, 0), (18 + k*20, 14)], DETAIL)
    slab(s, 140, 10, 0, 16, 16, 3, 3)
    post(s, 148, 18, 3, 80, 2.2)
    sg = front(s, 124, 22, 66)
    sg.plate(rr(48, 38, 4), 3)
    sg.rect(3, 3, 42, 32, 3, DETAIL)
    sg.line([(10, 8), (10, 22), (32, 22)], BOLD)
    sg.line([(27, 28), (33, 22), (27, 16)], BOLD)


# Shared with other figures.
class Surface:
    """Local drawing coordinates on an upright, leaning, or viewer-facing surface."""

    def __init__(self, scene, origin=(0, 0, 0), *, lean=0, rise=0, side=False, screen=False):
        self.scene = scene
        self.origin = origin
        self.lean = lean
        self.rise = rise
        self.side = side
        self.screen = screen

    def point(self, u, v, depth=0):
        x, y, z = self.origin
        if self.screen:
            return _screen(x, y, z, u, v, back=depth)
        offset = self.lean * v + depth
        height = z + v + self.rise * u
        if self.side:
            return x - offset, y - u, height
        return x + u, y - offset, height

    def line(self, points, ink=DETAIL, dashed=False):
        # The third coordinate is unused when this surface is passed to arrow().
        self.scene.line([self.point(*point[:2]) for point in points], ink, dashed)

    def loop(self, points, ink=EDGE, dashed=False):
        self.line([*points, points[0]], ink, dashed)

    def frame(self, u, v, width, height, radius=2, ink=DETAIL):
        self.loop(rounded(u, v, width, height, radius), ink)

    def plate(self, points, depth, ink=EDGE):
        """Extrude an outline while preserving recessed or scalloped edges."""
        front = [self.point(u, v) for u, v in points]
        back = [self.point(u, v, depth) for u, v in points]
        ends = [[project(point) for point in face] for face in (front, back)]
        sides = [
            Polygon((ends[0][i - 1], a, b, ends[1][i - 1]))
            for i, (a, b) in enumerate(zip(*ends))
        ]
        silhouette = unary_union([Polygon(end) for end in ends] + [p for p in sides if p.area > .01])
        self.scene.layers.append((silhouette.boundary, silhouette, ink))
        self.scene.face(front, ink)

    def arrow(self, points, ink=EDGE, head=5):
        arrow(self, [(u, v, 0) for u, v in points], ink, head)

    def glyph(self, kind, u, v, radius, ink=EDGE):
        for stroke in _strokes(kind, radius):
            self.line([(u + a, v + b) for a, b in stroke], ink)
