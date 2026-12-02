"""Shared helpers for slice s2 redraws: plates, slabs and objects that stay on the isometric axes.

A `Plane` maps artwork coordinates (u to the right, v up) onto one of the three axis planes, or
onto a plane tilted about a single horizontal axis. `slab` extrudes an outline drawn on a plane
along the plane's normal, so a plate's thickness always runs the right way.
"""
from math import cos, radians, sin

from shapely.geometry import Polygon
from shapely.ops import unary_union

from geometry import BOLD, DETAIL, EDGE, GUIDE, oval, project, rounded


class Plane:
    """A planar mapping (u, v, t) -> scene point; t moves along the normal toward the viewer."""

    def __init__(self, origin, u, v, n):
        self.o, self.u, self.v, self.n = origin, u, v, n

    def at(self, u, v, t=0):
        o, a, b, n = self.o, self.u, self.v, self.n
        return (o[0] + u*a[0] + v*b[0] + t*n[0],
                o[1] + u*a[1] + v*b[1] + t*n[1],
                o[2] + u*a[2] + v*b[2] + t*n[2])

    def lift(self, t):
        """The same plane moved t along its normal."""
        return Plane(self.at(0, 0, t), self.u, self.v, self.n)

    def __call__(self, u, v):
        return self.at(u, v)


def front(x=0, y=0, z=0):
    """The x-z plane at depth y, facing +y (the viewer's lower left); u runs along +x."""
    return Plane((x, y, z), (1, 0, 0), (0, 0, 1), (0, 1, 0))


def side(x=0, y=0, z=0):
    """The y-z plane at x, facing +x (the viewer's lower right); u runs along -y."""
    return Plane((x, y, z), (0, -1, 0), (0, 0, 1), (1, 0, 0))


def ground(x=0, y=0, z=0):
    """The horizontal plane at height z, facing up; u runs along +x, v along -y (away)."""
    return Plane((x, y, z), (1, 0, 0), (0, -1, 0), (0, 0, 1))


def leaning(x, y, z, angle):
    """An x-z plane leaning back by `angle` degrees about the x axis (an easel or a lid)."""
    a = radians(angle)
    return Plane((x, y, z), (1, 0, 0), (0, -sin(a), cos(a)), (0, cos(a), sin(a)))


def line(s, plane, points, ink=DETAIL, dashed=False):
    s.line([plane.at(u, v, .02) for u, v in points], ink, dashed)


def loop(s, plane, points, ink=DETAIL):
    line(s, plane, list(points) + [points[0]], ink)


def rrect(s, plane, u, v, w, h, r=2, ink=DETAIL):
    loop(s, plane, rounded(u, v, w, h, r), ink)


def circle(s, plane, u, v, r, ink=DETAIL, start=0, end=360):
    line(s, plane, oval(u, v, r, r, start, end, 48), ink)


def rows(s, plane, u, v, widths, gap=6, ink=DETAIL):
    """Printed text strokes, one per width, stacked downward from v."""
    for i, w in enumerate(widths):
        if w:
            line(s, plane, [(u, v - i*gap), (u + w, v - i*gap)], ink)


def slab(s, plane, outline, depth, ink=EDGE, face_ink=None):
    """Extrude a 2-D outline on `plane` back along its normal by `depth`; draw its front face."""
    face = [plane.at(u, v) for u, v in outline]
    back = [plane.at(u, v, -depth) for u, v in outline]
    pf = [project(p) for p in face]
    pb = [project(p) for p in back]
    parts = [Polygon(pf).buffer(0), Polygon(pb).buffer(0)]
    for i in range(len(pf)):
        j = (i + 1) % len(pf)
        quad = Polygon([pf[i], pf[j], pb[j], pb[i]])
        if quad.is_valid and quad.area > 1e-6:
            parts.append(quad)
    hull = unary_union(parts)
    s.layers.append((hull.boundary, hull, ink))
    s.face(face, face_ink or ink)
    return plane


def plate(s, plane, u, v, w, h, depth, r=3, ink=EDGE, face_ink=None):
    """A rounded rectangular plate on `plane`; returns the plane of its front face."""
    slab(s, plane, rounded(u, v, w, h, r), depth, ink, face_ink)
    return plane


def rod_x(s, x0, x1, y, z, r, ink=EDGE):
    """A round bar along x, with its visible end cap."""
    ring = lambda x: [(x, y + r*cos(radians(a)), z + r*sin(radians(a))) for a in range(0, 360, 10)]
    a, b = [project(p) for p in ring(x0)], [project(p) for p in ring(x1)]
    hull = unary_union([Polygon(a).buffer(0), Polygon(b).buffer(0),
                        Polygon(a + b).convex_hull])
    s.layers.append((hull.boundary, hull, ink))
    s.face(ring(x1), ink)


def drum(s, x, y, z, r, tier, tiers=3, *, top_ink=EDGE, lights=True, ghost_top=False):
    """A stacked database drum: tiers of disks with seams and status lights on the front."""
    for i in range(tiers):
        base = z + i*tier
        if ghost_top and i == tiers - 1:
            ring = oval(x, y, r, r)
            s.line([(a, b, base + tier) for a, b in ring], GUIDE, True)
            for a in (-45, 135):
                px, py = x + r*cos(radians(a)), y + r*sin(radians(a))
                s.line([(px, py, base), (px, py, base + tier)], GUIDE, True)
            continue
        s.disk(x, y, base, r, r, tier - 1.2, EDGE)
        s.disk(x, y, base + tier - 1.2, r - 1.5, r - 1.5, 1.2, DETAIL)
        if lights:
            for k, a in enumerate((62, 72, 82)):
                px, py = x + r*cos(radians(a)), y + r*sin(radians(a))
                h = base + tier*.42
                s.line([(px, py, h), (px, py, h + 1.6)], BOLD if (k == 0 and i == 0) else DETAIL)
            band = [(x + r*cos(radians(a)), y + r*sin(radians(a)), base + tier*.42)
                    for a in range(-10, 40, 4)]
            s.line(band, DETAIL)
    top = z + tiers*tier - (tier if ghost_top else 0)
    if not ghost_top:
        s.ellipse(x, y, top, r*.55, r*.55, DETAIL)
    if top_ink != EDGE:
        s.ellipse(x, y, top - 1.2 if not ghost_top else top, r, r, top_ink)
    return top


def desk_pad(s, w=86, h=96, rings=5):
    """A spiral desk pad standing as a tent on the desk; returns the front page plane."""
    lean = 14
    page = leaning(0, 0, 0, lean)
    # The back leaf: from the spine down and away from the viewer.
    top = page.at(0, h, -3)
    foot = (0, top[1] - h*sin(radians(24)), 0)
    s.face([(0, top[1], top[2]), (w, top[1], top[2]), (w, foot[1], 0), (0, foot[1], 0)], EDGE)
    # Under-pages, then the front page with its thickness along the page normal.
    plate(s, page.lift(-1.6), 0, 0, w, h - 2, 1.4, 1.5, DETAIL)
    plate(s, page, 0, 0, w, h - 4, 1.4, 1.5, EDGE)
    # Spiral rings around the spine, each in a y-z plane.
    spine = page.at(0, h - 1, -1.5)
    for i in range(rings):
        x = 10 + i*(w - 20)/(rings - 1)
        ring = [(x, spine[1] + 4*cos(radians(a)), spine[2] + 4.4*sin(radians(a))) for a in range(-110, 200, 10)]
        s.line(ring, EDGE)
    return page


def sheet(s, plane, w, h, depth=1.6, fold=11, ink=EDGE):
    """A sheet of paper with a folded upper-right corner, on any plane."""
    outline = [(0, 0), (w, 0), (w, h - fold), (w - fold, h), (0, h)]
    slab(s, plane, outline, depth, ink)
    line(s, plane, [(w - fold, h), (w - fold, h - fold), (w, h - fold)], DETAIL)


def flag_pole(s, x, y, z, height, size, ink=BOLD):
    """A pole with a pennant on the x-z plane."""
    s.tube([(x, y, z), (x, y, z + height)], 1.3)
    s.face([(x, y, z + height - 1), (x + size, y, z + height - size*.35),
            (x, y, z + height - size*.7)], ink)


__all__ = ["Plane", "circle", "desk_pad", "drum", "flag_pole", "front", "ground", "leaning", "line",
           "loop", "plate", "rod_x", "rows", "rrect", "sheet", "side", "slab"]


def open_book(s, w=62, d=84, *, tabs=0):
    """An open book lying flat with both page blocks sloping up toward the gutter.

    Returns the left and right page planes; u runs from the outer edge to the gutter on the left
    page and from the gutter outward on the right page, v runs away from the viewer.
    """
    from math import atan2, degrees
    s.box(-3, -3, 0, 2*w + 10, d + 6, 3, 2)
    lo, hi, gutter = 7, 11, 6
    slope = (hi - lo)/(w - 3)
    k = (1 + slope*slope) ** .5
    left = Plane((0, d, lo), (1, 0, slope), (0, -1, 0), (-slope/k, 0, 1/k))
    right = Plane((w + 4, d, hi), (1, 0, -slope), (0, -1, 0), (slope/k, 0, 1/k))
    # Left block: its front edge shows the stacked page edges.
    s.face([(0, d, 3), (w + 2, d, 3), (w + 2, d, gutter), (w - 3, d, hi), (0, d, lo)], EDGE)
    for z in (4.5, 5.8):
        s.line([(1, d, z), (w - 2, d, z + (z - 3)*.2)], DETAIL)
    s.face([left.at(0, 0), left.at(w - 3, 0), (w + 2, d, gutter), (w + 2, 0, gutter),
            left.at(w - 3, d), left.at(0, d)], EDGE)
    # Right block, front edge and outer side.
    s.face([(w + 2, d, 3), (2*w + 4, d, 3), (2*w + 4, d, lo), (w + 7, d, hi), (w + 2, d, gutter)], EDGE)
    for z in (4.5, 5.8):
        s.line([(w + 8, d, z + (z - 3)*.2), (2*w + 3, d, z)], DETAIL)
    s.face([(2*w + 4, d, 3), (2*w + 4, 0, 3), (2*w + 4, 0, lo), (2*w + 4, d, lo)], EDGE)
    s.face([(w + 2, d, gutter), (w + 2, 0, gutter), right.at(3, d), right.at(w, d),
            right.at(w, 0), right.at(3, 0)], EDGE)
    s.line([(w + 2, d - .5, gutter), (w + 2, .5, gutter)], DETAIL)
    for i in range(tabs):
        y = 14 + i*16
        s.box(2*w + 4, y, 3.2, 6, 10, 3, 1, BOLD if i == 1 else DETAIL)
    return left, right
