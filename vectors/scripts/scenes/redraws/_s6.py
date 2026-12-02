"""Isometric building blocks for slice s6 of the redraws.

Every surface lies on an axis plane or tilts about one horizontal axis. Solids are
prisms extruded along their face normal; detail is drawn on a `Face`, a planar (u, v)
mapping, so rows, keys and glyphs sit on the surface they belong to.
"""
from math import cos, radians, sin, sqrt

from shapely.geometry import MultiPoint, Polygon
from shapely.ops import unary_union

from geometry import BOLD, DETAIL, EDGE, GUIDE, oval, project, rounded
from scenes.redraws._kit import _strokes, badge, warning  # noqa: F401

VIEW = (1, 1, 1)


def _add(a, b, k=1):
    return (a[0] + b[0]*k, a[1] + b[1]*k, a[2] + b[2]*k)


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def _dot(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]


def _unit(a):
    n = sqrt(_dot(a, a)) or 1
    return (a[0]/n, a[1]/n, a[2]/n)


def _brk():
    """Ends the isometric tracer's current run, so strokes from separate calls are judged apart."""
    project((0, 0, 0))


def rect(w, h):
    return [(0, 0), (w, 0), (w, h), (0, h)]


def rrect(w, h, r):
    return rect(w, h) if r <= 0 else rounded(0, 0, w, h, r)


def circle(r, n=48, cx=0, cy=0):
    return [(cx + r*cos(radians(360*i/n)), cy + r*sin(radians(360*i/n))) for i in range(n)]


class Face:
    """A planar mapping (u, v) -> scene point: origin o, unit directions U and V."""

    def __init__(self, s, o, U=(1, 0, 0), V=(0, 1, 0)):
        self.s, self.o, self.U, self.V = s, o, U, V
        n = _unit(_cross(U, V))
        self.N = n if _dot(n, VIEW) >= 0 else tuple(-c for c in n)

    def p(self, u, v, w=0):
        o, U, V, N = self.o, self.U, self.V, self.N
        return (o[0] + u*U[0] + v*V[0] + w*N[0], o[1] + u*U[1] + v*V[1] + w*N[1], o[2] + u*U[2] + v*V[2] + w*N[2])

    def at(self, u, v, w=0):
        """A sub-face whose origin sits at (u, v), lifted w along the normal."""
        return Face(self.s, self.p(u, v, w), self.U, self.V)

    def line(self, pts, ink=DETAIL, dashed=False, w=.02):
        _brk()
        self.s.line([self.p(u, v, w) for u, v in pts], ink, dashed)

    def loop(self, pts, ink=DETAIL, dashed=False):
        pts = list(pts)
        self.line(pts + pts[:1], ink, dashed)

    def fill(self, pts, ink=EDGE, w=.02):
        """An occluding flat shape lying on the face."""
        self.s.face([self.p(u, v, w) for u, v in pts], ink)

    def box(self, u, v, w, h, r=0, ink=DETAIL, dashed=False):
        self.loop([(u + a, v + b) for a, b in rrect(w, h, r)], ink, dashed)

    def oval(self, u, v, ru, rv=None, ink=DETAIL, a0=0, a1=360, n=48):
        rv = ru if rv is None else rv
        self.line([(u + ru*cos(radians(a0 + (a1 - a0)*i/n)), v + rv*sin(radians(a0 + (a1 - a0)*i/n)))
                   for i in range(n + 1)], ink)

    def rows(self, u, v, widths, step=5, ink=DETAIL):
        """Text rows: each width is a line running along +u, stepping down -v."""
        for i, w in enumerate(widths):
            if w:
                self.line([(u, v - i*step), (u + w, v - i*step)], ink)

    def glyph(self, kind, u, v, r, ink=BOLD):
        k = -1 if self.flat() else 1
        for stroke in _strokes(kind, r):
            self.line([(u + a, v + k*b) for a, b in stroke], ink)

    def flat(self):
        """A face on the ground whose v runs toward the viewer: glyphs read with up = -v."""
        return abs(self.N[2]) > .99 and self.V[1] > .5

    def dots(self, u, v, nu, nv, gu, gv, r=.8, ink=DETAIL):
        for i in range(nu):
            for j in range(nv):
                self.oval(u + i*gu, v + j*gv, r, r, ink, n=12)

    def raise_(self, u, v, w, h, t, r=0, ink=EDGE):
        """A block standing proud of the face by t (a key, a button, a tile). Returns its cap."""
        pts = [self.p(u + a, v + b) for a, b in rrect(w, h, r)]
        prism(self.s, pts, tuple(c*t for c in self.N), ink, sharp=r <= 0)
        return self.at(u, v, t)

    def sink(self, u, v, w, h, r=0, ink=DETAIL):
        """A recess outline with an inner shadow edge (a slot or a well)."""
        self.box(u, v, w, h, r, ink)


def prism(s, pts, off, ink=EDGE, sharp=True, cap=True):
    """Extrude the planar polygon `pts` (3-D) by the vector `off`; draws silhouette, cap and edges."""
    _brk()
    top = [_add(p, off) for p in pts]
    hull = MultiPoint([project(p) for p in pts + top]).convex_hull
    parts = [Polygon([project(p) for p in pts]), Polygon([project(p) for p in top])]
    n = len(pts)
    for i in range(n):
        q = Polygon([project(pts[i-1]), project(pts[i]), project(top[i]), project(top[i-1])])
        if q.is_valid and q.area > 1e-6:
            parts.append(q)
    body = unary_union([p if p.is_valid else p.buffer(0) for p in parts])
    if body.geom_type != "Polygon":
        body = hull
    s.layers.append((body.boundary, body, ink))
    normal = _unit(_cross(_sub(pts[1], pts[0]), _sub(pts[2], pts[0])))
    if abs(_dot(normal, off)) < 1e-9:
        normal = _unit(_cross(_sub(pts[2], pts[0]), _sub(pts[-1], pts[0])))
    sign = 1 if _dot(normal, off) > 0 else -1
    capped = top if _dot(off, VIEW) > 0 else pts
    if cap:
        s.line(capped + capped[:1], ink)
    if not sharp:
        return
    cx = [sum(p[k] for p in pts)/n for k in range(3)]
    vis = []
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        out = _cross(_sub(b, a), off)
        mid = [(a[k] + b[k])/2 - cx[k] for k in range(3)]
        if _dot(out, mid) < 0:
            out = tuple(-c for c in out)
        vis.append(_dot(out, VIEW) > 1e-6)
    for i in range(n):
        if vis[i] and vis[i-1]:
            _brk()
            s.line([pts[i], top[i]], ink)
    _brk()
    del sign


def block(s, x, y, z, w, d, h, r=0, ink=EDGE):
    """A box standing on the ground; r rounds its corners in plan. Returns its top face."""
    pts = [(x + a, y + b, z) for a, b in rrect(w, d, r)]
    prism(s, pts, (0, 0, h), ink, sharp=r <= 0)
    return Face(s, (x, y, z + h))


def top(s, x, y, z):
    return Face(s, (x, y, z), (1, 0, 0), (0, 1, 0))


def front(s, x, y, z):
    """The +y face, looking at the viewer's lower left: u along +x, v up."""
    return Face(s, (x, y, z), (1, 0, 0), (0, 0, 1))


def side(s, x, y, z):
    """The +x face, looking at the viewer's lower right: u along -y, v up."""
    return Face(s, (x, y, z), (0, -1, 0), (0, 0, 1))


def panel(s, x, y, z, w, h, t=3, r=0, ink=EDGE):
    """An upright plate in the x-z plane, its face at depth y and its thickness toward -y."""
    pts = [(x + a, y, z + b) for a, b in rrect(w, h, r)]
    prism(s, pts, (0, -t, 0), ink, sharp=r <= 0)
    return front(s, x, y, z)


def spanel(s, x, y, z, w, h, t=3, r=0, ink=EDGE):
    """An upright plate in the y-z plane facing +x; u runs toward -y from y."""
    pts = [(x, y - a, z + b) for a, b in rrect(w, h, r)]
    prism(s, pts, (-t, 0, 0), ink, sharp=r <= 0)
    return side(s, x, y, z)


def slab(s, x, y, z, w, d, t=2, r=0, ink=EDGE):
    """A flat plate lying on the ground: a card, a sheet, a tray floor. Returns its top face."""
    return block(s, x, y, z, w, d, t, r, ink)


def tilted(s, x, y, z, w, h, lean, t=3, r=0, ink=EDGE):
    """A plate whose bottom edge runs along +x at (y, z) and leans back by `lean` degrees
    from upright about that horizontal edge (a lid, an easel board, a lectern)."""
    a = radians(lean)
    V = (0, -sin(a), cos(a))
    f = Face(s, (x, y, z), (1, 0, 0), V)
    pts = [f.p(u, v) for u, v in rrect(w, h, r)]
    back = (0, -cos(a)*t, -sin(a)*t)
    prism(s, pts, back, ink, sharp=r <= 0)
    return f


def stilted(s, x, y, z, w, h, lean, t=3, r=0, ink=EDGE):
    """Like `tilted`, for a plate facing +x: its bottom edge runs along -y from (x, y)."""
    a = radians(lean)
    V = (-sin(a), 0, cos(a))
    f = Face(s, (x, y, z), (0, -1, 0), V)
    pts = [f.p(u, v) for u, v in rrect(w, h, r)]
    prism(s, pts, (-cos(a)*t, 0, -sin(a)*t), ink, sharp=r <= 0)
    return f


def cyl(s, x, y, z, r, h, ink=EDGE):
    """An upright cylinder; returns the top face centred on its axis."""
    s.disk(x, y, z, r, r, h, ink)
    return Face(s, (x, y, z + h))


def hcyl(s, x, y, z, r, length, axis="x", ink=EDGE, n=40):
    """A horizontal cylinder along +x or +y from (x, y, z) (the axis point at its start)."""
    if axis == "x":
        ring = [(x, y + r*cos(radians(360*i/n)), z + r*sin(radians(360*i/n))) for i in range(n)]
        off = (length, 0, 0)
    else:
        ring = [(x + r*cos(radians(360*i/n)), y, z + r*sin(radians(360*i/n))) for i in range(n)]
        off = (0, length, 0)
    prism(s, ring, off, ink, sharp=False)
    if axis == "x":
        return Face(s, (x + length, y, z), (0, -1, 0), (0, 0, 1))
    return Face(s, (x, y + length, z), (1, 0, 0), (0, 0, 1))


def tube(s, pts, r, ink=EDGE):
    s.tube(pts, r, ink)


def turned(s, profile, x, y, z, ink=EDGE, n=60):
    """A body of revolution about the vertical: profile [(radius, height)], drawn as a hull."""
    rings = [[project((x + rr*cos(radians(360*i/n)), y + rr*sin(radians(360*i/n)), z + h)) for i in range(n)]
             for rr, h in profile]
    body = unary_union([MultiPoint(a + b).convex_hull for a, b in zip(rings, rings[1:])])
    s.layers.append((body.boundary, body, ink))
    return body


def rim(s, x, y, z, r, ink=EDGE, a0=0, a1=360):
    s.line([(x + r*cos(radians(a0 + (a1 - a0)*i/60)), y + r*sin(radians(a0 + (a1 - a0)*i/60)), z) for i in range(61)], ink)


def screen_rows(f, u, v, w, h, n=4, ink=DETAIL):
    step = h/(n + 1)
    for i in range(n):
        f.line([(u, v + h - step*(i + 1)), (u + w*(.9 if i % 3 else .6), v + h - step*(i + 1))], ink)


# Objects -------------------------------------------------------------------------------


def monitor(s, x=0, y=0, z=0, w=100, h=62, stand=True, t=4):
    """A desktop display on a foot; returns the screen face (origin lower left, inside bezel)."""
    if stand:
        block(s, x + w/2 - 16, y - 18, z, 32, 20, 2.5, 4)
        block(s, x + w/2 - 4, y - 10, z + 2.5, 8, 4, 18, 1.5)
    lift = 18 if stand else 0
    f = panel(s, x, y, z + lift, w, h, t, 4)
    f.box(3.5, 3.5, w - 7, h - 7, 2, DETAIL)
    return f.at(3.5, 3.5)


def laptop(s, x=0, y=0, z=0, w=100, d=64, h=62, lean=14):
    """An open laptop: a base with keys and a lid tilted back about its hinge. Returns the screen."""
    lid = tilted(s, x, y, z + 3, w, h, lean, 2.5, 4)
    lid.box(4, 4, w - 8, h - 8, 2, DETAIL)
    base = block(s, x, y, z, w, d, 3, 4)
    for j in range(4):
        for i in range(12):
            base.box(9 + i*(w - 18)/12, 8 + j*6, (w - 18)/12 - 1.4, 4.4, .6, DETAIL)
    base.box(w/2 - 15, d - 16, 30, 12, 1.5, DETAIL)
    return lid.at(4, 4)


def phone(s, x, y, z, w=34, d=66, t=4):
    """A phone lying flat; returns its screen face."""
    f = slab(s, x, y, z, w, d, t, 6)
    f.box(2.5, 2.5, w - 5, d - 5, 4, DETAIL)
    f.line([(w/2 - 5, 5.5), (w/2 + 5, 5.5)], DETAIL)
    return f.at(2.5, 2.5)


def tablet_stand(s, x=0, y=0, z=0, w=90, h=64, lean=18, t=3.5):
    """A tablet propped on a folding stand; returns its screen."""
    a = radians(lean)
    f = tilted(s, x, y, z + 6, w, h, lean, t, 5)
    # A ledge in front holds its foot.
    block(s, x - 4, y - 2, z, w + 8, 10, 6, 2)
    f.box(4, 4, w - 8, h - 8, 3, DETAIL)
    del a
    return f.at(4, 4)


def sheet(s, x, y, z, w, d, t=1, fold=0, ink=EDGE):
    """A flat sheet of paper on the ground, optionally with a folded corner; returns its face."""
    if fold:
        pts = [(0, 0), (w, 0), (w, d - fold), (w - fold, d), (0, d)]
        pts = [(0, 0), (w - fold, 0), (w, fold), (w, d), (0, d)]
        prism(s, [(x + a, y + b, z) for a, b in pts], (0, 0, t), ink)
        f = top(s, x, y, z + t)
        f.line([(w - fold, 0), (w - fold, fold), (w, fold)], DETAIL)
        return f
    return slab(s, x, y, z, w, d, t, 0, ink)


def stack(s, x, y, z, w, d, n=3, t=1.6, gap=.6, r=0):
    for i in range(n):
        f = slab(s, x, y, z + i*(t + gap), w, d, t, r)
    return f


def clipboard(s, x, y, z, w=64, d=86, t=3):
    """A clipboard lying flat with a sheet clipped on; returns the sheet face."""
    b = slab(s, x, y, z, w, d, t, 4)
    sh = slab(s, x + 5, y + 6, z + t, w - 10, d - 12, .8)
    c = block(s, x + w/2 - 12, y + 2, z + t + .8, 24, 9, 3, 3)
    c.box(6, 3, 12, 3, 1.4, DETAIL)
    del b
    return sh


def tent(s, x, y, z, w, h, spread=30, t=1.4):
    """A desk tent (a desk calendar, a table sign): two plates leaning on each other.
    Returns the front plate's face (u along +x, v up its slope)."""
    back = tilted(s, x, y - 2*h*sin(radians(spread)), z, w, h, -spread, t)
    del back
    f = tilted(s, x, y, z, w, h, spread, t)
    return f


def book(s, x, y, z, w=56, d=76, h=10, cover=1.6):
    """A closed book lying flat: page block, covers and spine on the -x side. Returns its cover."""
    block(s, x + 2, y + 1.5, z + cover, w - 3, d - 3, h - 2*cover, 1)
    f = side(s, x + w - 1, y + d - 1.5, z + cover)
    for k in range(1, 4):
        f.line([(1, (h - 2*cover)*k/4), (d - 4, (h - 2*cover)*k/4)], GUIDE)
    fr = front(s, x + 2, y + d - 1.5, z + cover)
    for k in range(1, 4):
        fr.line([(1, (h - 2*cover)*k/4), (w - 5, (h - 2*cover)*k/4)], GUIDE)
    slab(s, x, y, z, w, d, cover, 1.5)
    c = slab(s, x, y, z + h - cover, w, d, cover, 1.5)
    spine = side(s, x, y + d, z)
    del spine
    return c


def open_book(s, x, y, z, w=60, d=80, lift=8, pages=4):
    """An open book: two page blocks dipping toward the gutter along y. Returns (left, right) page faces."""
    slab(s, x - 2, y - 2, z, 2*w + 4, d + 4, 1.5, 2)
    a = radians(7)
    lf = Face(s, (x, y, z + 1.5 + pages + w*sin(a)), (cos(a), 0, -sin(a)), (0, 1, 0))
    rf = Face(s, (x + w, y, z + 1.5 + pages), (cos(a), 0, sin(a)), (0, 1, 0))
    prism(s, [lf.p(u, v) for u, v in rect(w, d)], (0, 0, -pages), EDGE)
    prism(s, [rf.p(u, v) for u, v in rect(w, d)], (0, 0, -pages - w*sin(a)), EDGE)
    for k in range(1, 4):
        s.line([(x + w + w*cos(a), y + d, z + 1.5 + pages*k/4 + w*sin(a)*k/4), (x + w, y + d, z + 1.5 + pages*k/4)], GUIDE)
    return lf, rf


def drawer_cabinet(s, x, y, z, w, d, h, n, open_=None, pull=26):
    """A cabinet with n drawers on its +y face; drawer `open_` slides out by `pull`."""
    block(s, x, y, z, w, d, h)
    f = front(s, x, y + d, z)
    dh = (h - 4)/n
    for i in range(n):
        if i == open_:
            continue
        f.box(3, 2 + i*dh + 1, w - 6, dh - 2, 1, DETAIL)
        f.line([(w/2 - 6, 2 + i*dh + dh*.55), (w/2 + 6, 2 + i*dh + dh*.55)], EDGE)
    if open_ is not None:
        i = open_
        zz = z + 2 + i*dh + 1
        f.fill([(3, 2 + i*dh + 1), (w - 3, 2 + i*dh + 1), (w - 3, 2 + (i + 1)*dh - 1), (3, 2 + (i + 1)*dh - 1)], DETAIL)
        # The drawer box: walls, then its front.
        tray = block(s, x + 4, y + d - 2, zz, w - 8, pull, dh - 3)
        tray.box(2, 0, w - 12, pull - 2, 0, DETAIL)
        df = panel(s, x + 3, y + d + pull, zz - .5, w - 6, dh - 2, 2, 1, BOLD)
        df.line([(w/2 - 9, dh*.5), (w/2 + 3, dh*.5)], BOLD)
        return tray
    return f


def envelope(s, x, y, z, w=84, d=54, t=2.5, open_=False):
    """A sealed envelope lying flat; returns its top face."""
    f = slab(s, x, y, z, w, d, t, 1.2)
    f.line([(0, d), (w/2, d*.42), (w, d)], DETAIL)
    f.line([(0, 0), (w*.38, d*.52)], GUIDE)
    f.line([(w, 0), (w*.62, d*.52)], GUIDE)
    return f


def card(s, x, y, z, w=86, d=54, t=2, r=4):
    """A plastic card lying flat; returns its face."""
    return slab(s, x, y, z, w, d, t, r)


def chip(f, u, v, w=13, h=10):
    f.box(u, v, w, h, 1.8, EDGE)
    f.line([(u, v + h/2), (u + w*.35, v + h/2)], DETAIL)
    f.line([(u + w*.65, v + h/2), (u + w, v + h/2)], DETAIL)
    f.line([(u + w*.35, v), (u + w*.35, v + h)], DETAIL)
    f.line([(u + w*.65, v), (u + w*.65, v + h)], DETAIL)


def coin_stack(s, x, y, z, r, n, h=3):
    for i in range(n):
        s.disk(x, y, z + i*h, r, r, h - .4)
    f = Face(s, (x, y, z + n*h - .4))
    f.oval(0, 0, r*.72, r*.72, DETAIL)
    return f


def jar(s, x, y, z, r=16, h=34, cap=8, label=True):
    """A pharmacy pill bottle with a ridged cap; returns its label face on the front."""
    s.disk(x, y, z, r, r, h)
    s.disk(x, y, z + h, r + 1.5, r + 1.5, cap)
    for k in range(1, 5):
        pass
    # Ridges on the cap's visible front.
    for a in range(-30, 135, 15):
        c, q = cos(radians(a)), sin(radians(a))
        s.line([(x + (r + 1.5)*c, y + (r + 1.5)*q, z + h + 1.2), (x + (r + 1.5)*c, y + (r + 1.5)*q, z + h + cap - 1.2)], DETAIL)
    if label:
        for zz in (z + h*.25, z + h*.75):
            s.line([(x + r*cos(radians(a)), y + r*sin(radians(a)), zz) for a in range(-40, 141, 5)], DETAIL)


def magnifier(s, x, y, z, r=14, handle=22, dirn=(1, 1), lift=2):
    """A magnifying glass lying flat on a surface: a thick open ring and a handle."""
    dx, dy = dirn
    n = sqrt(dx*dx + dy*dy)
    dx, dy = dx/n, dy/n
    s.tube([(x + dx*(r + 1), y + dy*(r + 1), z + lift), (x + dx*(r + handle), y + dy*(r + handle), z + lift)], 2.6, EDGE)
    s.ring(x, y, z, r + 2.2, r + 2.2, lift + 1.5, 3.2)
    return Face(s, (x, y, z + lift + 1.5))


def pin(s, x, y, z, r=6, h=12):
    """A push pin standing on a surface: a needle, a waist and a domed head."""
    s.line([(x, y, z), (x, y, z + 4)], EDGE)
    s.disk(x, y, z + 4, r*.75, r*.75, 1.6)
    s.disk(x, y, z + 5.6, r*.4, r*.4, h*.45)
    s.disk(x, y, z + 5.6 + h*.45, r, r, 3)


def stand_sign(s, x, y, z, w, h, t=3):
    """A plate held upright in a weighted base; returns the plate's front face."""
    block(s, x - 4, y - 8, z, w + 8, 14, 5, 2)
    return panel(s, x, y, z + 3, w, h, t, 2)


def bell(s, x, y, z, r=30, h=36):
    prof = [(r*1.12, 0), (r*1.12, 1.2), (r, 3), (r*.92, h*.3), (r*.72, h*.7), (r*.5, h*.9), (r*.2, h), (.1, h)]
    turned(s, prof, x, y, z)
    return prof


def door(s, x, y, z, w=40, h=78, t=5, ajar=0):
    """A door in a frame on the x-z plane; returns the door leaf face."""
    panel(s, x - 5, y, z, w + 10, h + 5, t + 2, 0)
    f = front(s, x, y, z)
    f.fill(rect(w, h), DETAIL)
    leaf = panel(s, x + .8, y + 1.2, z, w - 1.6, h - .8, 1.6)
    leaf.oval(w - 7, h*.48, 1.8, 1.8, EDGE)
    return leaf


def wedge(s, x, y, z, w, d, h0, h1, ink=EDGE):
    """A block whose top slopes from height h0 at its front (y + d) to h1 at its back (y).
    Returns the sloped top face: origin at the front left, u along +x, v up the slope."""
    prof = [(x, y + d, z), (x, y, z), (x, y, z + h1), (x, y + d, z + h0)]
    prism(s, prof, (w, 0, 0), ink)
    L = sqrt(d*d + (h1 - h0)**2)
    return Face(s, (x, y + d, z + h0), (1, 0, 0), (0, -d/L, (h1 - h0)/L))


def pos_terminal(s, x=0, y=0, z=0, w=46, d=78, card_out=True):
    """A card payment terminal: a sloped body with a screen and keypad, a card in its slot.
    Returns the screen face (origin lower left)."""
    if card_out:
        c = slab(s, x + 7, y + d - 30, z + 4, w - 14, 46, 1.2, 2)
        c.line([(4, 40), (w - 18, 40)], DETAIL)
    top_ = wedge(s, x, y, z, w, d, 9, 20)
    L = sqrt(d*d + 11**2)
    for j in range(4):
        for i in range(3):
            top_.box(8 + i*11, 6 + j*7.5, 8, 5, 1.2, DETAIL)
    scr = top_.at(6, 40)
    scr.box(0, 0, w - 12, L - 46, 2, EDGE)
    front(s, x, y + d, z).line([(8, 4.6), (w - 8, 4.6)], EDGE)
    return scr.at(0, 0)


def question(f, u, v, r, ink=BOLD):
    """A question mark printed on a face, centred at (u, v) with radius r."""
    k = -1 if f.flat() else 1
    arc_ = [(u + r*.5*cos(radians(a)), v + k*(r*.45 + r*.5*sin(radians(a)))) for a in range(160, -91, -15)]
    f.line(arc_ + [(u, v - k*r*.2)], ink)
    f.line([(u, v - k*r*.62), (u, v - k*r*.7)], ink)


def hourglass(s, x, y, z, r=12, h=40, sand=True):
    """An hourglass: two end discs joined by posts around a pinched glass."""
    s.disk(x, y, z, r + 3, r + 3, 3)
    prof = [(r, 3), (r*.96, h*.2), (r*.6, h*.38), (1.6, h/2), (r*.6, h*.62), (r*.96, h*.8), (r, h - 3)]
    turned(s, prof, x, y, z)
    for a in (-135, 45):
        px, py = x + (r + 1.2)*cos(radians(a)), y + (r + 1.2)*sin(radians(a))
        s.tube([(px, py, z + 3), (px, py, z + h - 3)], 1.1, EDGE)
    s.disk(x, y, z + h - 3, r + 3, r + 3, 3)
    if sand:
        s.line([(x + r*.55*cos(radians(a)), y + r*.55*sin(radians(a)), z + h*.33) for a in range(-45, 136, 10)], BOLD)
        s.line([(x, y, z + h/2), (x, y, z + h*.3)], BOLD)
    return prof


def hard_hat(s, x, y, z, r=24):
    s.disk(x, y, z, r*1.25, r*1.25, 1.6)
    turned(s, [(r, 1.6), (r*.98, r*.25), (r*.85, r*.55), (r*.6, r*.78), (r*.3, r*.9), (.1, r*.92)], x, y, z)
    s.line([(x + r*.12*cos(radians(a)) - r*.0, y + r*.12*sin(radians(a)), z) for a in ()], DETAIL)
    # A ridge running front to back over the crown.
    s.line([(x + r*.12, y + r*sin(radians(a))*.97, z + 1.6 + r*.9*cos(radians(a))*.98) for a in range(-80, 81, 8)], DETAIL)


def stamp(s, x, y, z, w=18, d=14):
    """A rubber stamp standing on a surface: a pad block, a neck and a turned knob."""
    k = w/18
    block(s, x, y, z, w, d, 5*k, 1.5)
    block(s, x + w/2 - 3*k, y + d/2 - 3*k, z + 5*k, 6*k, 6*k, 9*k, 2*k)
    turned(s, [(5*k, 0), (7*k, 3*k), (7.4*k, 6*k), (5.5*k, 9*k), (.1, 10*k)], x + w/2, y + d/2, z + 14*k)


def portrait(f, u, v, r, ink=EDGE):
    """The head-and-shoulders mark on a face, centred at (u, v)."""
    k = -1 if f.flat() else 1
    f.oval(u, v + k*r*.28, r*.26, r*.26, ink)
    f.line([(u + r*.5*cos(radians(a)), v + k*(-r*.5 + r*.5*sin(radians(a)))) for a in range(170, 9, -10)], ink)


def pencil(s, a, b, r=2.4, ink=EDGE):
    """A pencil lying on a surface from its tail a to its tip b (both 3-D points)."""
    d = [b[k] - a[k] for k in range(3)]
    L = sqrt(sum(c*c for c in d))
    cone = [a[k] + d[k]*(1 - 9/L) for k in range(3)]
    s.tube([a, tuple(cone)], r, ink)
    s.line([tuple(cone), b], ink)
    side = (-d[1]/L*r, d[0]/L*r, 0)
    s.line([_add(tuple(cone), side), b, _add(tuple(cone), side, -1)], ink)


def picture(f, u, v, w, h, ink=DETAIL):
    """A mountain landscape inside a frame on a face."""
    f.box(u, v, w, h, 1, ink)
    k = -1 if f.flat() else 1
    base = v if k > 0 else v + h
    f.line([(u + 2, base + k*h*.15), (u + w*.38, base + k*h*.6), (u + w*.58, base + k*h*.35),
            (u + w*.72, base + k*h*.5), (u + w - 2, base + k*h*.2)], ink)
    f.oval(u + w*.75, base + k*h*.78, h*.09, h*.09, ink)


def house(s, x, y, z, w, d, h, roof, ink=EDGE):
    """A gabled house: a block with a pitched roof whose ridge runs along x. Returns its front wall."""
    block(s, x, y, z, w, d, h, 0, ink)
    prism(s, [(x, y - 1, z + h), (x, y + d/2, z + h + roof), (x, y + d + 1, z + h)], (w, 0, 0), ink)
    return front(s, x, y + d, z)


def binder(s, x, y, z, w=56, h=80, d=20, tabs=(0, 1, 2), bold_tab=None):
    """A ring binder standing upright: covers on the x-z planes, the spine facing +x with a
    label pocket and finger hole, index tabs rising above the page block. Returns the front cover."""
    panel(s, x, y + 2, z, w, h, 2, 2)
    for k in tabs:
        tx = x + 6 + k*15
        f = panel(s, tx, y + 5 + k*3, z + h - 4, 12, 9, .8, 1.5, BOLD if k == bold_tab else EDGE)
        f.line([(3, 6), (9, 6)], DETAIL)
    pages = block(s, x + 1, y + 2, z + 2, w - 4, d - 4, h - 6)
    for k in range(1, 6):
        pages.line([(0, k*(d - 4)/6), (w - 4, k*(d - 4)/6)], GUIDE)
    cover = panel(s, x, y + d, z, w, h, 2, 2)
    spine = spanel(s, x + w, y + d, z, d, h, 2, 2)
    spine.box(4, h*.45, d - 8, h*.3, 1, DETAIL)
    spine.rows(6, h*.68, (d - 12, d - 14), 4)
    spine.oval(d/2, h*.2, 3, 5, EDGE)
    return cover


def key(s, x, y, z, L=60, r=12, t=2.4, ink=EDGE, teeth=(1, 0, 1, 1, 0)):
    """A flat key lying along +x: an open bow, a shaft and a toothed bit."""
    s.ring(x, y, z, r, r, t, r*.5)
    shaft = [(x + r - 1, y - 3), (x + L, y - 3), (x + L + 3, y), (x + L, y + 3)]
    bit = [(x + L, y + 3)]
    n = len(teeth)
    step = (L - r - 8)/n
    for i, tt in enumerate(reversed(teeth)):
        a = x + L - 2 - i*step
        bit += [(a, y + 3 + (6 if tt else 3)), (a - step*.6, y + 3 + (6 if tt else 3)), (a - step, y + 3)]
    bit += [(x + r - 1, y + 3)]
    pts = [(a, b, z) for a, b in shaft + bit[1:]]
    prism(s, pts, (0, 0, t), ink, sharp=False)
    return Face(s, (x, y, z + t))


def desk(s, x, y, z, w, d, h, t=4):
    """A table: four square legs under a top. Returns the top face."""
    for (a, b) in ((2, 2), (w - 6, 2), (2, d - 6), (w - 6, d - 6)):
        block(s, x + a, y + b, z, 4, 4, h - t)
    return block(s, x, y, z + h - t, w, d, t)


def camera(s, x, y, z, w=60, d=26, h=38):
    """A camera body with a lens on its +y face, a grip, a shutter button and a viewfinder hump.
    Returns the lens front face."""
    block(s, x + w*.35, y + 4, z + h, w*.3, d - 8, 8, 2)
    block(s, x, y, z, w, d, h, 4)
    s.disk(x + w*.82, y + d*.5, z + h, 3.4, 3.4, 2.4)
    s.disk(x + w*.15, y + d*.5, z + h, 4, 4, 1.6)
    fr = front(s, x, y + d, z)
    fr.box(3, 4, 10, h - 8, 3, DETAIL)
    lens = hcyl(s, x + w/2, y + d, z + h*.48, h*.34, 10, "y")
    hcyl(s, x + w/2, y + d + 10, z + h*.48, h*.3, 6, "y")
    f = Face(s, (x + w/2, y + d + 16, z + h*.48), (1, 0, 0), (0, 0, 1))
    f.oval(0, 0, h*.2, h*.2, DETAIL)
    f.oval(0, 0, h*.1, h*.1, DETAIL)
    del lens
    return f


def upright_key(s, x, y, z, L=30, r=6, ink=EDGE, t=1.2):
    """A key hanging bit-down in the x-z plane from a ring at (x, y, z)."""
    pts = [(x + r*cos(radians(a)), y, z + r*sin(radians(a))) for a in range(-60, 241, 15)]
    pts += [(x - 2, y, z - r - L*.55), (x - 5, y, z - r - L*.55), (x - 5, y, z - r - L*.7), (x - 2, y, z - r - L*.7),
            (x - 2, y, z - r - L*.78), (x - 5.5, y, z - r - L*.78), (x - 5.5, y, z - r - L), (x + 2, y, z - r - L)]
    pts += [(x + 2, y, z - r*.85)]
    prism(s, pts, (0, -t, 0), ink, sharp=False)
    s.line([(x + r*.45*cos(radians(a)), y + .05, z + r*.45*sin(radians(a))) for a in range(0, 361, 15)], ink)


def gear(r, teeth=12, depth=None):
    depth = depth or r*.16
    pts = []
    for i in range(teeth*4):
        a = 360*i/(teeth*4)
        rr = r if (i % 4) in (1, 2) else r - depth
        pts.append((rr*cos(radians(a)), rr*sin(radians(a))))
    return pts


def keyboard(s, x, y, z, bold=None, pressed=None):
    """A low-profile keyboard with five rows of keycaps. `bold` names a key (row, col) to draw in
    bold; a pressed key sits lower. Row 1 starts with a wide Tab key at col 0."""
    base = block(s, x, y, z, 160, 60, 6, 3)
    rows = [[10]*14, [15] + [10]*12 + [15], [18] + [10]*11 + [22], [24] + [10]*10 + [26], [14, 12, 14, 66, 14, 12, 14]]
    for j, row in enumerate(rows):
        u = 4
        for i, w in enumerate(row):
            wide = w*1.0 + (len(row) - 1 and 0)
            ink = BOLD if (j, i) == bold else EDGE
            h = 1.2 if (j, i) == pressed else 3.2
            base.raise_(u, 4 + j*10.6, wide - 1.4, 9, h, 1.6, ink)
            u += w + (160 - 8 - sum(row))/max(len(row) - 1, 1) if j == 4 else w
    return base


def card_holder(s, x=0, y=0, z=0, n=4, ink=EDGE):
    """A desk business-card holder: a weighted base and a lip, cards leaning back in it.
    Returns the front card's face (u along +x, v up its slope)."""
    block(s, x - 6, y - 14, z, 112, 40, 6, 3)
    for k in range(n - 1):
        tilted(s, x + k*1.2, y - 6 + k*2.2, z + 6, 100, 60, 18, .8, 2)
    f = tilted(s, x, y + 2, z + 6, 100, 60, 18, .8, 2, ink)
    block(s, x - 6, y + 14, z, 112, 12, 16, 2)
    return f


def map_pin(s, x, y, z, r=12, t=4, ink=EDGE):
    """A map pin standing upright in the x-z plane, its point at (x, y, z)."""
    pts = [(x, y, z)] + [(x + r*cos(radians(a)), y, z + 2.2*r + r*sin(radians(a))) for a in range(-40, 221, 10)]
    prism(s, pts, (0, -t, 0), ink, sharp=False)
    s.line([(x + r*.42*cos(radians(a)), y + .05, z + 2.2*r + r*.42*sin(radians(a))) for a in range(0, 361, 15)], ink)


def studio_mic(s, x=0, y=0, z=0, ink=EDGE):
    """A broadcast microphone in a shock-mount ring on a weighted desk stand."""
    s.disk(x, y, z, 22, 22, 4)
    s.tube([(x, y, z + 4), (x, y, z + 40)], 2.2, EDGE)
    s.tube([(x - 18, y, z + 40), (x - 18, y, z + 62), (x + 18, y, z + 62), (x + 18, y, z + 40)], 1.2, EDGE)
    turned(s, [(12, 0), (12.6, 4), (13, 40), (12, 48), (8, 54), (.1, 56)], x, y, z + 30, ink)
    for k in range(10):
        zz = z + 34 + k*3.6
        s.line([(x + 13*cos(radians(a)), y + 13*sin(radians(a)), zz) for a in range(-50, 141, 10)], DETAIL)
    s.line([(x + 13.3*cos(radians(a)), y + 13.3*sin(radians(a)), z + 50) for a in range(-50, 141, 10)], EDGE)
    s.ring(x, y, z + 44, 17, 17, 3, 2.4)


def socket_strip(s, x, y, z, n=5):
    """A power strip lying flat with n sockets on its top; returns the top face."""
    f = block(s, x, y, z, 26, 24*n + 16, 10, 4)
    for i in range(n):
        f.oval(13, 14 + i*24, 8, 8, DETAIL)
        f.line([(10, 12 + i*24), (10, 16 + i*24)], DETAIL)
        f.line([(16, 12 + i*24), (16, 16 + i*24)], DETAIL)
    return f


def padlock(s, x, y, z, w=40, h=34, t=14, ink=EDGE, open_=False):
    """A padlock body standing in the x-z plane with a round shackle; returns its front face."""
    r = w*.32
    lift = 10 if open_ else 0
    pts = [(x + w/2 - r, y - t/2, z + h - 4 + lift)]
    pts += [(x + w/2 + r*cos(radians(a)), y - t/2, z + h + lift + r*sin(radians(a))) for a in range(180, -1, -10)]
    pts += [(x + w/2 + r, y - t/2, z + h - 4)]
    s.tube(pts, w*.07, ink)
    f = panel(s, x, y, z, w, h, t, 6, ink)
    f.oval(w/2, h*.58, 3.4, 3.4, ink)
    f.line([(w/2, h*.5), (w/2, h*.28)], ink)
    return f


def trophy(s, x, y, z, k=1.0, ink=EDGE):
    block(s, x - 8*k, y - 8*k, z, 16*k, 16*k, 7*k, 1)
    turned(s, [(3*k, 7*k), (2*k, 12*k), (2*k, 15*k), (6*k, 18*k), (10*k, 24*k), (11*k, 32*k), (11.4*k, 33*k)], x, y, z, ink)
    for sgn in (-1, 1):
        s.tube([(x + sgn*10*k, y, z + 30*k), (x + sgn*15*k, y, z + 28*k), (x + sgn*14*k, y, z + 22*k), (x + sgn*9*k, y, z + 21*k)], .9, ink)


def alarm_clock(s, x=0, y=0, z=0, ringing=False):
    """A twin-bell alarm clock standing on feet, its dial on the +y face. Returns the dial face."""
    for dx in (-18, 18):
        s.tube([(x + dx, y - 4, z), (x + dx*.8, y - 4, z + 12)], 1.6, EDGE)
    for dx in (-22, 22):
        turned(s, [(.1, 0), (10, 0), (12, 4), (11, 8), (6, 11), (.1, 12)], x + dx, y - 6, z + 58 + (3 if ringing else 0))
    s.tube([(x - 22, y - 6, z + 62), (x, y - 6, z + 70), (x + 22, y - 6, z + 62)], 1.1, EDGE)
    if ringing:
        s.tube([(x, y - 6, z + 54), (x + 6, y - 6, z + 66)], 1.2, BOLD)
        s.disk(x + 6, y - 6, z + 66, 2.4, 2.4, 3, BOLD)
    hcyl(s, x, y - 14, z + 40, 30, 14, "y")
    f = Face(s, (x, y, z + 40), (1, 0, 0), (0, 0, 1))
    f.oval(0, 0, 25, 25, DETAIL)
    for a in range(0, 360, 30):
        f.line([(21*cos(radians(a)), 21*sin(radians(a))), (24*cos(radians(a)), 24*sin(radians(a)))], DETAIL)
    return f
