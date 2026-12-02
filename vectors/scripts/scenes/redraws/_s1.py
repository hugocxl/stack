"""Helpers for the s1 redraws (build-queue to credit-limit-increase).

Everything here is built on the isometric axes: a face mapper turns 2-D artwork (u, v) into
scene points on one of the three axis planes, or on a plane hinged about one horizontal axis.
Solids are plates extruded along their own normal, boxes, and turned bodies, so every
surface reads as part of a real object.
"""
from math import cos, radians, sin

from shapely.geometry import MultiPoint

from geometry import BOLD, DETAIL, EDGE, GUIDE, oval, project, rounded, surface_normal
from scenes.redraws._kit import arrow, badge, glyph, warning
from scenes.redraws._sf import arc, capsule, lip, plate, smooth, squircle, turned

__all__ = ["BOLD", "DETAIL", "EDGE", "GUIDE", "arc", "arrow", "badge", "capsule", "glyph", "lip", "oval",
           "plate", "rounded", "smooth", "squircle", "turned", "warning"]


# ---------------------------------------------------------------- face mappers

def top(x=0, y=0, z=0):
    """The ground plane at height z: u along +x, v along +y (toward the viewer's lower left)."""
    return lambda u, v: (x + u, y + v, z)


def front(x=0, y=0, z=0):
    """A wall facing +y (the viewer's lower left): u along +x, v up."""
    return lambda u, v: (x + u, y, z + v)


def side(x=0, y=0, z=0):
    """A wall facing +x (the viewer's lower right): u along -y (screen right), v up."""
    return lambda u, v: (x, y - u, z + v)


def tilt(x, y, z, angle):
    """A plane hinged on the x-parallel line through (x, y, z), rising toward -y at `angle`
    degrees from the ground (90 is upright, facing +y). u along +x, v up the slope."""
    c, q = cos(radians(angle)), sin(radians(angle))
    return lambda u, v: (x + u, y - v*c, z + v*q)


def tilt_side(x, y, z, angle):
    """A plane hinged on the y-parallel line through (x, y, z), rising toward -x, facing +x.
    u along -y (screen right), v up the slope."""
    c, q = cos(radians(angle)), sin(radians(angle))
    return lambda u, v: (x - v*c, y - u, z + v*q)


def shift(at, du=0, dv=0):
    return lambda u, v: at(u + du, v + dv)


# ---------------------------------------------------------------- marks on a face

def seg(s, at, pts, ink=DETAIL, dashed=False):
    s.line([at(u, v) for u, v in pts], ink, dashed)


def loop(s, at, pts, ink=DETAIL, dashed=False):
    pts = list(pts)
    s.line([at(u, v) for u, v in pts + pts[:1]], ink, dashed)


def rr(s, at, u, v, w, h, r=2, ink=DETAIL, dashed=False):
    loop(s, at, rounded(u, v, w, h, r), ink, dashed)


def circ(s, at, u, v, r, ink=DETAIL, a0=0, a1=360, n=48):
    seg(s, at, oval(u, v, r, r, a0, a1, n), ink)


def fill(s, at, pts, ink=EDGE, openings=()):
    """An opaque flat face on a mapper (hides what was drawn behind it)."""
    s.face([at(u, v) for u, v in pts], ink, openings=[[at(u, v) for u, v in o] for o in openings])


def back_of(at):
    return tuple(-c for c in surface_normal(at))


def slab(s, at, pts, depth, ink=EDGE, rim=True):
    """Extrude 2-D outline `pts` on `at` by `depth` away from the viewer; returns `at`."""
    return plate(s, at, pts, depth, back_of(at), ink, rim)


def raised(s, at, pts, height, ink=EDGE, rim=True):
    """Extrude outline `pts` on `at` by `height` toward the viewer; returns the raised face."""
    n = surface_normal(at)
    lifted = lambda u, v: tuple(p + c*height for p, c in zip(at(u, v), n))
    plate(s, lifted, pts, height, tuple(-c for c in n), ink, rim)
    return lifted


def dotgrid(s, at, u, v, cols, rows, gap, r=.8, ink=DETAIL):
    for i in range(cols):
        for j in range(rows):
            circ(s, at, u + i*gap, v + j*gap, r, ink, n=10)


def lines(s, at, u, v, widths, step, ink=DETAIL):
    """Text-like rows going down from (u, v)."""
    for k, w in enumerate(widths):
        seg(s, at, [(u, v - k*step), (u + w, v - k*step)], ink)


def slots(s, at, u, v, w, count, step, ink=DETAIL):
    """Horizontal vent slots stacked upward."""
    for k in range(count):
        seg(s, at, [(u, v + k*step), (u + w, v + k*step)], ink)


# ---------------------------------------------------------------- solids

def blk(s, x, y, z, w, d, h, r=1.5, ink=EDGE, edge=True):
    """A box that also draws its near vertical edge, so the two sides read as planes."""
    s.box(x, y, z, w, d, h, r, ink)
    if edge and h > 2:
        k = .29*min(r, min(w, d)/2)
        s.line([(x + w - k, y + d - k, z), (x + w - k, y + d - k, z + h)], ink)


def cyl(s, x, y, z, r, h, ink=EDGE, ring=True):
    s.disk(x, y, z, r, r, h, ink)
    if ring:
        s.ellipse(x, y, z + h, r, r, ink)


def prism(s, ring, vec, ink=EDGE, near=True):
    """A convex prism from a 3-D ring pushed along `vec`; draws the ring's outline if `near`."""
    far = [(x + vec[0], y + vec[1], z + vec[2]) for x, y, z in ring]
    hull = MultiPoint([project(p) for p in ring + far]).convex_hull
    s.layers.append((hull.boundary, hull, ink))
    if near:
        s.line(ring + ring[:1], ink)


def rod_x(s, x0, x1, y, z, r, ink=EDGE, n=36):
    """A round bar along x from x0 to x1; its +x end is the visible one."""
    ring = [(x1, y + r*cos(radians(360*i/n)), z + r*sin(radians(360*i/n))) for i in range(n)]
    prism(s, ring, (x0 - x1, 0, 0), ink)


def rod_y(s, y0, y1, x, z, r, ink=EDGE, n=36):
    """A round bar along y from y0 to y1; its +y end is the visible one."""
    ring = [(x + r*cos(radians(360*i/n)), y1, z + r*sin(radians(360*i/n))) for i in range(n)]
    prism(s, ring, (0, y0 - y1, 0), ink)


def leg(s, x, y, z0, z1, r=1.4, ink=EDGE):
    s.tube([(x, y, z0), (x, y, z1)], r, ink)


# ---------------------------------------------------------------- objects

def keycaps(s, x, y, z, cols, rows, kw=6, kd=6, gap=1.6, h=1.6, bold=None, pressed=None):
    """A grid of keycaps on a deck at height z; `bold` is (col, row) of the focal key."""
    for j in range(rows):
        for i in range(cols):
            kx, ky = x + i*(kw + gap), y + j*(kd + gap)
            ink = BOLD if bold == (i, j) else EDGE
            hh = h*.4 if pressed == (i, j) else h
            s.box(kx, ky, z, kw, kd, hh, 1.2, ink)


def laptop(s, x=0, y=0, w=96, d=62, lid=66, angle=78, keys=True):
    """An open laptop facing +y; returns the lid's screen mapper with its origin at the
    lower-left of the display area (u right, v up)."""
    hinge_y, base_h = y, 4
    # Lid first: it stands behind the base.
    at = tilt(x, hinge_y + 1, base_h, angle)
    slab(s, at, squircle(w, lid, 5), 3)
    rr(s, at, 4, 4, w - 8, lid - 8, 2.5, DETAIL)
    blk(s, x, y, 0, w, d, base_h, 4)
    deck = top(x, y, base_h)
    if keys:
        kx = (w - 13*5.2 - 12*1.4)/2
        for j in range(4):
            for i in range(13):
                rr(s, deck, kx + i*6.6, 5 + j*6.2, 5.2, 4.8, 1, DETAIL)
    rr(s, deck, w/2 - 17, d - 21, 34, 17, 2.5, DETAIL)
    return shift(at, 7, 7)


def monitor(s, x=0, y=0, w=100, h=64, lift=24, depth=5):
    """A desktop monitor on a stand, screen facing +y; returns the screen mapper (inner area
    with origin at its lower-left)."""
    blk(s, x + w/2 - 18, y - 22, 0, 36, 26, 3, 6)
    s.box(x + w/2 - 5, y - 18, 3, 10, 5, lift + 8, 1.5)
    at = front(x, y, lift)
    slab(s, at, squircle(w, h, 4), depth)
    rr(s, at, 4, 6, w - 8, h - 10, 2, DETAIL)
    return shift(at, 6, 8)


def phone_flat(s, x, y, z=0, w=34, d=66, ink=EDGE):
    """A phone lying on its back; returns the screen mapper (u along x, v along y)."""
    blk(s, x, y, z, w, d, 3.5, 6, ink)
    at = top(x, y, z + 3.5)
    rr(s, at, 3, 3, w - 6, d - 6, 4, DETAIL)
    seg(s, at, [(w/2 - 5, 6), (w/2 + 5, 6)], DETAIL)
    return shift(at, 3, 3)


def phone_up(s, x, y, z=0, w=34, h=66, depth=4, ink=EDGE):
    """A phone standing upright facing +y; returns the screen mapper."""
    at = front(x, y, z)
    slab(s, at, squircle(w, h, 6), depth, ink)
    rr(s, at, 3, 3, w - 6, h - 6, 4, DETAIL)
    seg(s, at, [(w/2 - 5, h - 6), (w/2 + 5, h - 6)], DETAIL)
    return shift(at, 3, 3)


def locker_bank(s, x=0, y=0, cols=3, rows=3, cw=24, rh=22, d=30, open_at=None, inside=None, bold=True):
    """A parcel locker bank facing +y: a control column with screen and keypad, then
    `cols` x `rows` doors; `open_at` = (col, row) swings that door open on its right hinge.

    `inside(s, floor, w, d, h)` draws the compartment's contents on its floor mapper.
    Returns the front-face mapper.
    """
    C = 20
    W, H = C + cols*cw + 4, rows*rh + 14
    blk(s, x, y - d, 0, W, d, H, 1.5)
    fr = front(x, y, 0)
    cell = lambda i, j: (C + 2 + i*cw + 1, 10 + j*rh + 1)
    w_, h_ = cw - 2, rh - 2
    if open_at:
        u, v = cell(*open_at)
        bx, yb = x + u, y - d + 3
        s.face([(bx, yb, v), (bx + w_, yb, v), (bx + w_, yb, v + h_), (bx, yb, v + h_)], DETAIL)
        s.face([(bx, yb, v), (bx + w_, yb, v), (bx + w_, y, v), (bx, y, v)], DETAIL)
        s.face([(bx, yb, v), (bx, y, v), (bx, y, v + h_), (bx, yb, v + h_)], DETAIL)
        if inside:
            inside(s, top(bx, yb, v), w_, d - 3, h_)
        fill(s, fr, [(0, 0), (W, 0), (W, H), (0, H)], EDGE,
             openings=[[(u, v), (u + w_, v), (u + w_, v + h_), (u, v + h_)]])
        s.face([(x + W, y, 0), (x + W, y - d, 0), (x + W, y - d, H), (x + W, y, H)], EDGE)
    s.box(x - 1.5, y - d - 1.5, H, W + 3, d + 3, 2.5, 1.5)
    for i in range(cols):
        for j in range(rows):
            if (i, j) == open_at:
                continue
            u, v = cell(i, j)
            rr(s, fr, u, v, w_, h_, 1.2, EDGE)
            seg(s, fr, [(u + 3, v + h_/2 - 3), (u + 3, v + h_/2 + 3)], DETAIL)
            dotgrid(s, fr, u + w_ - 9, v + h_ - 4, 3, 1, 2.2, .45)
    # Control column: screen, keypad and a receipt slot.
    rr(s, fr, 3, H - 26, C - 4, 14, 1.5, EDGE)
    for j in range(4):
        for i in range(3):
            rr(s, fr, 4.5 + i*4.6, H - 33 - j*4.4, 3.4, 3, .6, DETAIL)
    seg(s, fr, [(5, 22), (C - 3, 22)], EDGE)
    seg(s, fr, [(4, 5), (W - 4, 5)], DETAIL)
    if open_at:
        u, v = cell(*open_at)
        reach = w_*.92
        hx = x + u + w_
        ink = BOLD if bold else EDGE
        s.line([(hx + 1.6, y, v + h_), (hx + 1.6, y + reach, v + h_), (hx + 1.6, y + reach, v)], DETAIL)
        s.face([(hx, y, v), (hx, y + reach, v), (hx, y + reach, v + h_), (hx, y, v + h_)], ink)
        door = side(hx, y + reach, v)
        seg(s, door, [(3, h_/2 - 3), (3, h_/2 + 3)], DETAIL)
        dotgrid(s, door, reach - 9, h_ - 4, 3, 1, 2.2, .45)
    return fr


def desk_phone(s, x=0, y=0, lifted=True):
    """An office desk phone: a sloped keypad body with the handset in or above its cradle."""
    # Body: a wedge sloping down toward +y.
    W, D, H0, H1 = 64, 52, 8, 20
    hs = lambda X, Y: (X, Y, H1 - (Y - y)*(H1 - H0)/D)
    s.face([(x, y, 0), (x + W, y, 0), (x + W, y + D, 0), (x, y + D, 0)])
    s.face([(x + W, y, 0), (x + W, y + D, 0), hs(x + W, y + D), hs(x + W, y)])
    s.face([(x, y + D, 0), (x + W, y + D, 0), hs(x + W, y + D), hs(x, y + D)])
    s.face([hs(x, y), hs(x + W, y), hs(x + W, y + D), hs(x, y + D)])
    deck = lambda u, v: hs(x + u, y + v)
    for j in range(4):
        for i in range(3):
            rr(s, deck, 36 + i*8, 14 + j*8, 6, 5.5, 1.4, DETAIL)
    rr(s, deck, 36, 4, 22, 7, 1.5, DETAIL)
    # Cradle: two raised saddles on the left half.
    for v in (8, 38):
        s.box(x + 6, y + v, hs(0, y + v)[2] - 1, 22, 7, 3, 2)
    # Handset: a bar with two caps, lifted above the cradle.
    lift = 22 if lifted else 4
    zc = hs(0, y + 24)[2] + lift
    hx = x + 17
    s.tube([(hx, y + 6, zc + 3), (hx, y + 14, zc + 6), (hx, y + 34, zc + 6), (hx, y + 42, zc + 3)], 3.4, BOLD if lifted else EDGE)
    for v in (4, 44):
        s.box(hx - 6, y + v - 4, zc - 2, 12, 8, 5, 3, BOLD if lifted else EDGE)


def tray(s, x, y, z, w, d, h, wall=2, inside=None, ink=EDGE, r=1):
    """An open-topped box: the cavity is drawn, then `inside(s, floor, w, d, h)` for its
    contents, then the near walls so they hide the contents' lower parts."""
    s.box(x, y, z, w, d, h, r, ink)
    xi, yi, wi, di, zf = x + wall, y + wall, w - 2*wall, d - 2*wall, z + min(wall, h - .5)
    s.face([(xi, yi, zf), (xi + wi, yi, zf), (xi + wi, yi + di, zf), (xi, yi + di, zf)], DETAIL)
    s.face([(xi, yi, z + h), (xi + wi, yi, z + h), (xi + wi, yi, zf), (xi, yi, zf)], DETAIL)
    s.face([(xi, yi, z + h), (xi, yi + di, z + h), (xi, yi + di, zf), (xi, yi, zf)], DETAIL)
    s.line([(xi, yi + di, z + h), (xi, yi, z + h), (xi + wi, yi, z + h)], ink)
    if inside:
        inside(s, top(xi, yi, zf), wi, di, z + h - zf)
    s.face([(x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)], ink)
    s.face([(x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h)], ink)
    s.face([(x, yi + di, z + h), (x + w, yi + di, z + h), (x + w, y + d, z + h), (x, y + d, z + h)], ink)
    s.face([(xi + wi, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (xi + wi, y + d, z + h)], ink)
    return front(x, y + d, z)


def chair(s, cx, cy, facing="+y", seat=16, size=14, back=16, ink=EDGE):
    """A four-legged chair centred at (cx, cy); `facing` is the way a sitter would face."""
    x0, y0 = cx - size/2, cy - size/2
    br = {"+y": (x0, y0, size, 2), "-y": (x0, y0 + size - 2, size, 2),
          "+x": (x0, y0, 2, size), "-x": (x0 + size - 2, y0, 2, size)}[facing]
    behind = facing in ("+y", "+x")
    if behind:
        s.box(br[0], br[1], seat, br[2], br[3], back + 2, .8, ink)
    for lx, ly in sorted([(x0 + 1.5, y0 + 1.5), (x0 + size - 1.5, y0 + 1.5), (x0 + 1.5, y0 + size - 1.5),
                          (x0 + size - 1.5, y0 + size - 1.5)], key=lambda p: p[0] + p[1]):
        leg(s, lx, ly, 0, seat, 1, ink)
    s.box(x0, y0, seat, size, size, 2, 1.5, ink)
    if not behind:
        s.box(br[0], br[1], seat, br[2], br[3], back + 2, .8, ink)


def rbox(s, o, ex, ey, ez, ink=EDGE, edges=True):
    """A box from corner `o` along edge vectors ex, ey, ez (any orientation): its silhouette and
    the outlines of its faces that look toward the viewer."""
    add = lambda *v: tuple(sum(c) for c in zip(*v))
    P = {(i, j, k): add(o, tuple(c*i for c in ex), tuple(c*j for c in ey), tuple(c*k for c in ez))
         for i in (0, 1) for j in (0, 1) for k in (0, 1)}
    hull = MultiPoint([project(p) for p in P.values()]).convex_hull
    s.layers.append((hull.boundary, hull, ink))
    if not edges:
        return P
    cross = lambda a, b: (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])
    faces = [((0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)), ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)),
             ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)), ((0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)),
             ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)), ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))]
    centre = tuple(sum(p[i] for p in P.values())/8 for i in range(3))
    for f in faces:
        pts = [P[k] for k in f]
        n = cross(tuple(b - a for a, b in zip(pts[0], pts[1])), tuple(b - a for a, b in zip(pts[0], pts[3])))
        mid = tuple(sum(p[i] for p in pts)/4 for i in range(3))
        out = tuple(m - c for m, c in zip(mid, centre))
        if sum(a*b for a, b in zip(n, out)) < 0:
            n = tuple(-c for c in n)
        if sum(n) > 1e-6:
            s.line(pts + pts[:1], ink)
    return P


def card_flat(s, x, y, z=0, w=54, d=34, ink=EDGE, chip=True):
    """A payment card lying flat; returns its top mapper (u along x, v along y)."""
    s.box(x, y, z, w, d, 1.4, 3, ink)
    at = top(x, y, z + 1.4)
    if chip:
        rr(s, at, 6, 8, 9, 7, 1.5, EDGE)
        seg(s, at, [(6, 11.5), (15, 11.5)])
        for k in range(4):
            seg(s, at, [(6 + k*8, d - 9), (12 + k*8, d - 9)])
        seg(s, at, [(6, d - 5), (24, d - 5)])
    return at


def loupe(s, at, u, v, r, ink=EDGE, handle=(1, -1)):
    """A magnifier ring with a handle printed in plane `at` (an axis wall), standing proud of it."""
    hu, hv = handle
    k = (hu*hu + hv*hv) ** .5
    hu, hv = hu/k, hv/k
    s.tube([at(u + hu*r*1.05, v + hv*r*1.05), at(u + hu*r*1.9, v + hv*r*1.9)], r*.13, ink)
    s.face([at(a, b) for a, b in oval(u, v, r, r, count=60)], ink,
           openings=[[at(a, b) for a, b in oval(u, v, r*.8, r*.8, count=60)]])


def seal(s, at, u, v, r, ink=EDGE, ribbons=True):
    """A rosette seal with two ribbon tails printed on a face."""
    if ribbons:
        for sgn in (-1, 1):
            loop(s, at, [(u + sgn*r*.3, v - r*.6), (u + sgn*r*.75, v - r*1.9), (u + sgn*r*.45, v - r*1.65),
                         (u + sgn*r*.2, v - r*1.95), (u + sgn*r*.05, v - r*.7)], ink)
    pts = [(u + r*(1 + .08*cos(radians(a*12)))*cos(radians(a)), v + r*(1 + .08*cos(radians(a*12)))*sin(radians(a)))
           for a in range(0, 360, 4)]
    fill(s, lambda a, b: at(a, b), pts, ink)
    circ(s, at, u, v, r*.62, DETAIL)


def certificate_face(s, at, w, h, ink=EDGE, seal_ink=EDGE):
    """Border, title rule, body lines, signature and seal of a certificate on face `at`."""
    rr(s, at, 4, 4, w - 8, h - 8, 1, DETAIL)
    rr(s, at, 6, 6, w - 12, h - 12, 1, DETAIL)
    seg(s, at, [(w*.25, h - 15), (w*.75, h - 15)], ink)
    for k, f in enumerate((.6, .5, .55)):
        seg(s, at, [(w*(.5 - f/2), h - 23 - k*5), (w*(.5 + f/2), h - 23 - k*5)])
    seg(s, at, [(12, 15), (w*.42, 15)])
    seal(s, at, w*.72, 18, 7, seal_ink)


def frame(s, at, w, h, depth=3, ink=EDGE, mould=4):
    """A picture frame on face `at`: a moulded border standing proud of its contents."""
    slab(s, at, [(0, 0), (w, 0), (w, h), (0, h)], depth, ink)
    rr(s, at, mould, mould, w - 2*mould, h - 2*mould, .5, ink)
    for a, b in (((0, 0), (mould, mould)), ((w, 0), (w - mould, mould)), ((w, h), (w - mould, h - mould)), ((0, h), (mould, h - mould))):
        seg(s, at, [a, b], DETAIL)
    return shift(at, mould, mould)


def easel_stand(s, x, y, w, h, angle=76, depth=3, ink=EDGE):
    """A desk frame leaning back on a strut; returns its face mapper (origin at lower-left)."""
    at = tilt(x, y, 0, angle)
    top_ = at(w/2, h*.7)
    s.tube([(x + w/2, y - h*.55, 0), top_], 1.2, ink)
    return at


def pushpin(s, x, y, z, ink=BOLD, r=3.2):
    """A push pin stuck into a +y-facing board at (x, y, z): needle, waist and round head."""
    s.line([(x, y, z), (x, y + 3, z)], EDGE)
    rod_y(s, y + 3, y + 7, x, z, r*.55, ink)
    rod_y(s, y + 6, y + 8.5, x, z, r, ink)


def pencil(s, a, b, r=2.2, ink=EDGE):
    """A pencil from tip `a` to cap `b`: a sharpened cone, a round barrel and a ferrule."""
    d = [q - p for p, q in zip(a, b)]
    L = sum(c*c for c in d) ** .5
    u = [c/L for c in d]
    p = lambda t, k=0: tuple(a[i] + u[i]*t + n[i]*k for i in range(3))
    n = (u[1], -u[0], 0) if abs(u[2]) < .9 else (1, 0, 0)
    m = sum(c*c for c in n) ** .5
    n = [c/m for c in n]
    s.tube([p(9), b], r, ink)
    s.line([p(L - 6, -r), p(L - 6, r)], DETAIL)
    s.line([p(L - 4, -r), p(L - 4, r)], DETAIL)
    s.face([a, p(9, r), p(9, -r)], ink)
    s.line([p(2.5, -r*.28), p(2.5, r*.28)], ink)


def open_book(s, x, y, z, w, d, thick=5, ink=EDGE):
    """An open book lying flat, spine along y at the middle; returns (left, right) page mappers."""
    s.box(x - 2, y - 2, z, w + 4, d + 4, 1.4, 2, ink)
    zt = z + 1.4
    half = w/2
    for side_x, sgn in ((x, 1), (x + half, -1)):
        pts = []
        for k in range(13):
            t = k/12
            uu = t*half
            sag = thick*(1 - (1 - t)**2) if sgn > 0 else thick*(1 - t**2)
            pts.append((side_x + uu, sag))
        foot = [(px, y) for px, _ in pts] + [(px, y + d) for px, _ in pts[::-1]]
        s.face([(px, y, zt) for px, _ in pts] + [(px, y, zt + h) for px, h in pts[::-1]], ink)
        s.face([(px, y, zt + h) for px, h in pts] + [(px, y + d, zt + h) for px, h in pts[::-1]], ink)
        s.face([(px, y + d, zt) for px, _ in pts] + [(px, y + d, zt + h) for px, h in pts[::-1]], ink)
    s.line([(x + half, y, zt), (x + half, y + d, zt)], DETAIL)
    lift = lambda X: thick*(1 - (1 - (X - x)/half)**2) if X <= x + half else thick*(1 - ((X - x - half)/half)**2)
    left = lambda u, v: (x + u, y + v, zt + lift(x + u))
    right = lambda u, v: (x + half + u, y + v, zt + lift(x + half + u))
    return left, right


def lectern(s, x, y, w=40, d=30, h=52, ink=EDGE):
    """A lectern facing -y (the speaker stands behind it at -y): front panel toward +y,
    a sloped reading top. Returns the front panel mapper."""
    blk(s, x - 4, y - 4, 0, w + 8, d + 8, 4, 2)
    blk(s, x, y, 4, w, d, h - 4, 1.5, ink)
    fr = front(x, y + d, 4)
    rr(s, fr, 5, 6, w - 10, h - 22, 1.5, DETAIL)
    s.face([(x - 3, y + d + 3, h), (x + w + 3, y + d + 3, h), (x + w + 3, y - 3, h + 10), (x - 3, y - 3, h + 10)], ink)
    s.face([(x + w + 3, y + d + 3, h), (x + w + 3, y - 3, h + 10), (x + w + 3, y - 3, h + 7), (x + w + 3, y + d + 3, h - 3)], ink)
    s.face([(x - 3, y + d + 3, h), (x + w + 3, y + d + 3, h), (x + w + 3, y + d + 3, h - 3), (x - 3, y + d + 3, h - 3)], ink)
    return fr


def clipboard(s, x, y, w=60, d=84, ink=EDGE):
    """A clipboard lying flat with a sheet under its clip; returns the sheet mapper (v grows
    toward the clip, so text runs top-down from v = d - 16)."""
    s.box(x, y, 0, w, d, 2.4, 3, ink)
    sheet = slab(s, top(x + 4, y + 8, 3.2), [(0, 0), (w - 8, 0), (w - 8, d - 12), (0, d - 12)], .8)
    s.box(x + w/2 - 13, y + 2, 2.4, 26, 10, 3.5, 3, ink)
    rod_x(s, x + w/2 - 9, x + w/2 + 9, y + 9, 6.5, 1.6, ink)
    flip = lambda u, v: sheet(u, (d - 12) - v)
    return flip


def notepad(s, x, y, w=60, d=80, ink=EDGE):
    """A spiral-bound notepad lying flat; returns the page mapper (u along x, v along y)."""
    s.box(x, y, 0, w, d, 5, 2, ink)
    for z in (1.5, 3):
        s.line([(x + 2, y + d, z), (x + w - 2, y + d, z)], DETAIL)
        s.line([(x + w, y + 2, z), (x + w, y + d - 2, z)], DETAIL)
    at = top(x, y, 5)
    for k in range(10):
        u = 5 + k*(w - 10)/9
        circ(s, at, u, 6, 1.1, DETAIL, n=12)
        s.line([(x + u, y + 6, 5), (x + u, y + 4, 7.5), (x + u, y + 1, 7.5), (x + u, y - 1, 5), (x + u, y - .5, 3)], EDGE)
    return at


def crt_terminal(s, x=0, y=0, ink=EDGE):
    """A boxy computer terminal with a deep tapered body and a keyboard in front; returns
    the screen mapper (origin at the screen's lower-left, 64 x 44)."""
    s.face([(x + 6, y - 50, 14), (x + 76, y - 50, 14), (x + 76, y - 50, 62), (x + 6, y - 50, 62)], ink)
    s.face([(x + 76, y - 50, 14), (x + 82, y, 4), (x + 82, y, 72), (x + 76, y - 50, 62)], ink)
    s.face([(x + 6, y - 50, 62), (x + 76, y - 50, 62), (x + 82, y, 72), (x, y, 72)], ink)
    blk(s, x, y, 4, 82, 6, 68, 4, ink)
    s.box(x + 10, y - 40, 0, 62, 44, 4, 3)
    at = front(x, y + 6, 4)
    rr(s, at, 5, 12, 72, 52, 5, ink)
    rr(s, at, 9, 16, 64, 44, 4, DETAIL)
    slots(s, at, 60, 4, 14, 2, 3)
    circ(s, at, 10, 6, 1.8, EDGE)
    blk(s, x + 2, y + 16, 0, 78, 30, 4, 3)
    for j in range(3):
        for i in range(11):
            s.box(x + 6 + i*6.6, y + 19 + j*8, 4, 5, 6, 1.6, 1)
    return shift(at, 9, 16)


def brick(s, x, y, z, nx, ny, ink=EDGE, h=9.6, p=8):
    """A studded building brick nx by ny studs."""
    blk(s, x, y, z, nx*p, ny*p, h, .6, ink)
    for j in range(ny):
        for i in range(nx):
            cyl(s, x + p/2 + i*p, y + p/2 + j*p, z + h, 2.4, 1.7, ink)


def baseplate(s, x, y, nx, ny, skip=(), p=8):
    blk(s, x, y, 0, nx*p, ny*p, 3.2, .6)
    for j in range(ny):
        for i in range(nx):
            if (i, j) not in skip:
                cyl(s, x + p/2 + i*p, y + p/2 + j*p, 3.2, 2.4, 1.7)


def tent(s, x=0, y=0, L=90, W=60, H=48, door_open=True, ink=EDGE):
    """A ridge tent along x with its door at the +x end, guy ropes and pegs."""
    # Ground sheet.
    s.box(x - 6, y - 6, 0, L + 22, W + 12, .8, 2)
    for gx, gy in ((x - 6, y - 8), (x + L + 2, y - 8)):
        s.line([(gx, gy, 0), (gx + 6, y + W/2 - 2, H - 2)], DETAIL)
        s.line([(gx - 1, gy, 0), (gx + 1, gy, 3)], EDGE)
    ridge = lambda X: (X, y + W/2, H)
    s.face([(x, y, 0), (x + L, y, 0), ridge(x + L), ridge(x)], ink)
    s.face([(x, y + W, 0), (x + L, y + W, 0), ridge(x + L), ridge(x)], ink)
    for k in range(1, 4):
        s.line([(x + k*L/4, y + W, 0), (x + k*L/4, y + W/2, H)], DETAIL)
    s.face([(x + L, y, 0), (x + L, y + W, 0), ridge(x + L)], ink)
    if door_open:
        s.face([(x + L, y + W*.3, 0), (x + L, y + W*.7, 0), (x + L, y + W/2, H*.8)], DETAIL)
        s.face([(x + L, y + W/2, H*.8), (x + L, y + W*.7, 0), (x + L + 10, y + W*.78, 0)], ink)
    s.line([(x + L, y + W/2, 0), (x + L, y + W/2, H + 6)], EDGE)
    for gx, gy in ((x - 6, y + W + 8), (x + L + 2, y + W + 8)):
        s.line([(gx, gy, 0), (gx + 6, y + W/2 + 2, H - 2)], DETAIL)
        s.line([(gx - 1, gy, 0), (gx + 1, gy, 3)], EDGE)
    s.line([ridge(x + L), (x + L + 12, y + W/2, 0)], DETAIL)
