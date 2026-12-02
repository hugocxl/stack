"""Isometric building blocks for the slice s5 redraws.

Every surface here lies on an axis plane or tilts about one horizontal axis. A `F` frame maps
2-D artwork (u right, v up) onto such a plane, and plates extrude along the plane's own normal,
so thickness never runs straight down the screen. Draw back to front: later layers hide
earlier ones. The viewer looks from +x, +y, +z: the front-left face looks along +y, the
front-right face along +x.
"""
from math import cos, radians, sin

from shapely.geometry import MultiPoint, Polygon
from shapely.ops import unary_union

from geometry import BOLD, DETAIL, EDGE, GUIDE, oval, project, rounded
from scenes.redraws._kit import _strokes, badge, warning  # noqa: F401

VIEW = (1, 1, 1)


def _cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def _unit(v):
    n = sum(c*c for c in v) ** .5
    return tuple(c/n for c in v)


def rr(w, h, r=3, x=0, y=0):
    """A rounded rectangle outline with continuous corners, origin at its lower left."""
    return rounded(x, y, w, h, r)


def circ(x, y, r, n=48):
    return oval(x, y, r, r, count=n)[:-1]


class F:
    """A plane through `o` spanned by unit vectors u (artwork right) and v (artwork up)."""

    def __init__(self, s, o, u, v):
        self.s, self.o, self.u, self.v = s, tuple(o), _unit(u), _unit(v)
        n = _unit(_cross(self.u, self.v))
        self.n = n if sum(a*b for a, b in zip(n, VIEW)) >= 0 else tuple(-c for c in n)

    def p(self, a, b, w=0):
        return tuple(self.o[i] + a*self.u[i] + b*self.v[i] + w*self.n[i] for i in range(3))

    def at(self, a=0, b=0, w=0):
        """The same plane moved: origin to (a, b), lifted w toward the viewer along the normal."""
        return F(self.s, self.p(a, b, w), self.u, self.v)

    # printed marks ----------------------------------------------------------------------
    def line(self, pts, ink=DETAIL, dashed=False):
        self.s.line([self.p(*q) for q in pts], ink, dashed)

    def loop(self, pts, ink=DETAIL, dashed=False):
        pts = list(pts)
        self.line(pts + pts[:1], ink, dashed)

    def rect(self, x, y, w, h, r=1.5, ink=DETAIL, dashed=False):
        self.loop(rounded(x, y, w, h, r) if r else [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], ink, dashed)

    def circle(self, x, y, r, ink=DETAIL, a0=0, a1=360, dashed=False):
        self.line(oval(x, y, r, r, a0, a1, 48), ink, dashed)

    def rules(self, x, y, widths, gap=5, ink=DETAIL):
        for i, w in enumerate(widths):
            if w:
                self.line([(x, y - i*gap), (x + w, y - i*gap)], ink)

    def glyph(self, kind, x, y, r, ink=BOLD):
        for stroke in _strokes(kind, r):
            self.line([(x + a, y + b) for a, b in stroke], ink)

    def grid(self, x, y, w, h, nx, ny, ink=DETAIL):
        for i in range(nx + 1):
            self.line([(x + w*i/nx, y), (x + w*i/nx, y + h)], ink)
        for j in range(ny + 1):
            self.line([(x, y + h*j/ny), (x + w, y + h*j/ny)], ink)

    def dots(self, x, y, nx, ny, gap=4, r=.7, ink=DETAIL):
        for i in range(nx):
            for j in range(ny):
                self.circle(x + i*gap, y + j*gap, r, ink)

    def slots(self, x, y, n, w, gap=3.2, ink=DETAIL):
        """A row of short vertical vent slots."""
        for i in range(n):
            self.line([(x + i*gap, y), (x + i*gap, y + w)], ink)

    def face(self, pts, ink=EDGE):
        """An opaque flat panel lying in the plane (no thickness)."""
        self.s.face([self.p(*q) for q in pts], ink)

    # solids ------------------------------------------------------------------------------
    def plate(self, outline, depth, ink=EDGE, rim_ink=None, rim=True):
        """Extrude `outline` by `depth` behind the plane (against the normal). The front face is
        the plane itself, so marks printed afterwards sit on it."""
        front = [self.p(a, b) for a, b in outline]
        rear = [self.p(a, b, -depth) for a, b in outline]
        fp, rp = [project(q) for q in front], [project(q) for q in rear]
        parts = [Polygon(fp).buffer(0), Polygon(rp).buffer(0)]
        for i in range(len(fp)):
            quad = Polygon([fp[i-1], fp[i], rp[i], rp[i-1]])
            if quad.area > 1e-5:
                parts.append(quad if quad.is_valid else quad.buffer(0))
        body = unary_union(parts)
        self.s.layers.append((body.boundary, body, ink))
        if rim:
            self.s.line(front + front[:1], rim_ink or ink)
        return self

    def raised(self, outline, h, ink=EDGE):
        """A plate standing proud of this plane by h; returns the frame of its top."""
        top = self.at(0, 0, h)
        top.plate(outline, h, ink)
        return top

    def key(self, x, y, w, h, lift=1.6, r=1.4, ink=EDGE):
        """A small raised key or tile."""
        return self.raised(rounded(x, y, w, h, r), lift, ink)

    def well(self, x, y, w, h, r=1.5, depth=1.2, ink=DETAIL):
        """A shallow recess: its rim and the inner wall seen on the far sides."""
        self.rect(x, y, w, h, r, ink)
        self.rect(x + depth*.7, y + depth*.7, w - depth*1.4, h - depth*1.4, max(r - .5, .3), GUIDE)


# planes ------------------------------------------------------------------------------------
def front(s, x=0, y=0, z=0):
    """The x-z plane facing the viewer's lower left (+y)."""
    return F(s, (x, y, z), (1, 0, 0), (0, 0, 1))


def side(s, x=0, y=0, z=0):
    """The y-z plane facing the viewer's lower right (+x); artwork runs toward -y."""
    return F(s, (x, y, z), (0, -1, 0), (0, 0, 1))


def top(s, x=0, y=0, z=0):
    """The ground plane; u runs along +x, v away along -y."""
    return F(s, (x, y, z), (1, 0, 0), (0, -1, 0))


def top_y(s, x=0, y=0, z=0):
    """The ground plane read from the right: u runs along -y, v along -x."""
    return F(s, (x, y, z), (0, -1, 0), (-1, 0, 0))


def lean(s, x=0, y=0, z=0, a=15):
    """An x-z plane leaning back by `a` degrees about the x axis (an easel, a lid)."""
    return F(s, (x, y, z), (1, 0, 0), (0, -sin(radians(a)), cos(radians(a))))


def lean_side(s, x=0, y=0, z=0, a=15):
    """A y-z plane leaning back by `a` degrees about the y axis."""
    return F(s, (x, y, z), (0, -1, 0), (-sin(radians(a)), 0, cos(radians(a))))


# solids -------------------------------------------------------------------------------------
class Block:
    def __init__(self, s, x, y, z, w, d, h):
        self.top = top(s, x, y + d, z + h)
        self.front = front(s, x, y + d, z)
        self.side = side(s, x + w, y + d, z)
        self.x, self.y, self.z, self.w, self.d, self.h = x, y, z, w, d, h


def block(s, x, y, z, w, d, h, ink=EDGE, top_ink=None):
    """A sharp box with its three visible faces drawn, so every near edge shows."""
    s.face([(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)], top_ink or ink)
    s.face([(x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)], ink)
    s.face([(x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h)], ink)
    return Block(s, x, y, z, w, d, h)


def slab(s, x, y, z, w, d, h, r=4, ink=EDGE):
    """A rounded slab: continuous corners in plan, a silhouette and its near top edge."""
    s.box(x, y, z, w, d, h, r, ink)
    return Block(s, x, y, z, w, d, h)


def cyl(s, x, y, z, r, h, ink=EDGE, top_ring=None):
    s.disk(x, y, z, r, r, h, ink)
    if top_ring:
        s.ellipse(x, y, z + h, top_ring, top_ring, DETAIL)
    return (x, y, z + h)


def post(s, x, y, z, h, r=1.6, ink=EDGE):
    s.tube([(x, y, z), (x, y, z + h)], r, ink)


# objects -----------------------------------------------------------------------------------
def laptop(s, x=0, y=0, z=0, w=124, d=82, tilt=14, lid=None, keys=True, ink=EDGE):
    """An open laptop: a base with keys and a trackpad, its lid hinged at the back and leaning
    back by `tilt` degrees. Returns the frame of the screen (inset, origin lower left) and its size."""
    lid = lid or d*.92
    hinge = lean(s, x, y, z + 4.5, tilt)
    hinge.plate(rr(w, lid, 5), 2.6, ink)
    hinge.rect(5, 5, w - 10, lid - 10, 2.5, DETAIL)
    base = slab(s, x, y, z, w, d, 4.5, 5, ink)
    t = base.top
    if keys:
        kx, ky, kw = 12, d - 14, (w - 24)
        for row in range(4):
            n = 12 if row < 3 else 9
            gap = kw/12
            off = 0 if row < 3 else gap*1.5
            for i in range(n):
                t.rect(kx + off + i*gap + .6, ky - row*7.2 - 5.4, gap - 1.2, 5.4, .8, DETAIL)
        t.rect(w/2 - 20, 6, 40, d - 50, 2, DETAIL)
    return hinge.at(5, 5), (w - 10, lid - 10)


def monitor(s, x=0, y=0, z=0, w=120, h=78, lift=22, depth=5, ink=EDGE):
    """A desktop display on a neck and a flat foot. Returns the screen frame (inset) and size."""
    cx = x + w/2
    slab(s, cx - 24, y - depth - 30, z, 48, 32, 3, 5, ink)
    block(s, cx - 6, y - depth - 12, z + 3, 12, 6, lift + 12, ink)
    f = front(s, x, y, z + lift)
    f.plate(rr(w, h, 4), depth, ink)
    f.rect(4, 4, w - 8, h - 8, 2, DETAIL)
    return f.at(4, 4), (w - 8, h - 8)


def phone(s, f, w=44, h=88, depth=4, ink=EDGE):
    """A phone on frame `f` (lying or standing). Returns the screen frame and its size."""
    f.plate(rr(w, h, 8), depth, ink)
    f.rect(3, 3, w - 6, h - 6, 6, DETAIL)
    f.rect(w/2 - 6, h - 8, 12, 3, 1.5, DETAIL)
    return f.at(5, 6), (w - 10, h - 16)


def clipboard(s, f, w=78, h=100, ink=EDGE, clip=True, sheet=True):
    """A clipboard on frame `f`: a board, a sheet and a clip. Returns the sheet frame and size."""
    f.plate(rr(w, h, 5), 3, ink)
    sw, sh = w - 12, h - 18
    pf = f.at(6, 6, .01)
    if sheet:
        pf.face(rr(sw, sh, 1.2), EDGE)
    if clip:
        c = f.at(w/2 - 15, h - 16, .6)
        c.plate([(0, 0), (30, 0), (30, 8), (21, 8), (19, 13), (11, 13), (9, 8), (0, 8)], 2.2, ink)
        c.circle(15, 9.5, 1.6, DETAIL)
    return pf, (sw, sh)


def standing_board(s, x, y, z, w, h, tilt=12, depth=3, ink=EDGE, r=4):
    """A board leaning back on a rear leg (easel style). Returns its front frame."""
    f = lean(s, x, y, z, tilt)
    s.face([(x + w/2 - 4, y - 3, z + h*.55), (x + w/2 + 4, y - 3, z + h*.55),
            (x + w/2 + 4, y - h*.55, z), (x + w/2 - 4, y - h*.55, z)], ink)
    f.plate(rr(w, h, r), depth, ink)
    return f


def envelope(s, x=0, y=0, z=0, w=110, h=70, flap=True, opened=True, insert=None, ink=EDGE):
    """An envelope standing on its long edge on the x-z plane. If `insert` is a function, it is
    called with (frame, w, h) between the back and the front pocket to draw what rises out."""
    back = front(s, x, y, z)
    if opened and flap:
        back.plate([(0, h - .5), (w, h - .5), (w/2, h + h*.48)], 1.2, ink)
        back.line([(w*.1, h + 2), (w/2, h + h*.4)], GUIDE)
    back.plate(rr(w, h, 2.5), 1.2, ink)
    if insert:
        insert(front(s, x, y + 1.5, z), w, h)
    pocket = front(s, x, y + 4, z)
    if opened:
        pocket.plate([(0, 0), (w, 0), (w, h*.72), (w*.5, h*.3), (0, h*.72)], 2.8, ink)
        pocket.line([(0, 0), (w*.42, h*.36)], DETAIL)
        pocket.line([(w, 0), (w*.58, h*.36)], DETAIL)
    else:
        pocket.plate(rr(w, h, 2.5), 2.8, ink)
        pocket.line([(1.5, h - 1.5), (w/2, h*.38), (w - 1.5, h - 1.5)], EDGE)
        pocket.line([(1.5, 1.5), (w*.4, h*.48)], DETAIL)
        pocket.line([(w - 1.5, 1.5), (w*.6, h*.48)], DETAIL)
    return pocket


def tent_calendar(s, x=0, y=0, z=0, w=108, h=84, tilt=20, rings=5, ink=EDGE):
    """A desk tent calendar: two boards leaning together, wire rings along the ridge.
    Returns the front page frame (inside the binding margin) and its size."""
    t = radians(tilt)
    ridge_y, ridge_z = y - h*sin(t), z + h*cos(t)
    back = F(s, (x, y - 2*h*sin(t), z), (1, 0, 0), (0, sin(t), cos(t)))
    back.plate(rr(w, h, 3), 2, ink)
    f = F(s, (x, y, z), (1, 0, 0), (0, -sin(t), cos(t)))
    f.plate(rr(w, h, 3), 2.5, ink)
    page = f.at(0, 0, .01)
    page.face(rr(w, h - 9, 2.5), EDGE)
    for i in range(rings):
        rx = x + w*(i + .5)/rings
        pts = [(rx, ridge_y + 6*cos(radians(a)), ridge_z - 7 + 7*sin(radians(a))) for a in range(-80, 260, 15)]
        s.tube(pts, .9, EDGE)
    return f.at(6, 5, .02), (w - 12, h - 18)


def cabinet(s, x, y, z, w, d, h, rows=3, ink=EDGE):
    """A drawer cabinet. Returns the Block and the front-face drawer frames (bottom first)."""
    b = block(s, x, y, z, w, d, h, ink)
    gap = 3
    dh = (h - gap*(rows + 1))/rows
    drawers = []
    for i in range(rows):
        f = b.front.at(gap, gap + i*(dh + gap))
        f.rect(0, 0, w - 2*gap, dh, 1.5, EDGE)
        f.rect((w - 2*gap)/2 - 8, dh*.6, 16, 3, 1.4, DETAIL)
        drawers.append(f)
    return b, drawers, dh


def card_stand(s, x, y, z, w=96, h=62, art=None, ink=EDGE, depth=2.4, tilt=8):
    """A card held upright in a slotted desk stand. Returns the card frame."""
    f = lean(s, x, y, z + 6, tilt)
    f.plate(rr(w, h, 6), depth, ink)
    b = slab(s, x - 8, y - 12, z, w + 16, 22, 8, 4, ink)
    b.top.line([(6, 10), (w + 10, 10)], DETAIL)
    return f


def signpost(s, x, y, z, w=70, h=50, pole=70, ink=EDGE, poles=1):
    """A freestanding sign: a panel on one or two posts over a small footing. Returns the panel frame."""
    xs = [x + w/2] if poles == 1 else [x + 10, x + w - 10]
    for px in xs:
        slab(s, px - 7, y - 9, z, 14, 14, 3, 3, ink)
        post(s, px, y - 2, z + 3, pole, 2, ink)
    f = front(s, x, y, z + pole - 4)
    f.plate(rr(w, h, 4), 4, ink)
    f.rect(3.5, 3.5, w - 7, h - 7, 2.5, DETAIL)
    return f


def open_book(s, x=0, y=0, z=0, w=64, d=88, rise=16, ink=EDGE, pages=5):
    """An open book lying on the ground, spine along y at x. Each page block tilts about the spine.
    Returns (left page frame, right page frame), each origin at the page's front outer corner."""
    a = radians(rise)
    slab(s, x - w*cos(a) - 4, y - 3, z, 2*w*cos(a) + 8, d + 6, 2.5, 2, ink)
    z0 = z + 2.5
    lift = 5
    lx, lz = x - w*cos(a), z0 + lift + w*sin(a)
    # page edges stacked under the outer edge of each block
    s.face([(lx, y + d, lz), (lx, y + d, z0), (x, y + d, z0), (x, y + d, z0 + lift)], ink)
    s.face([(x + w*cos(a), y, z0), (x + w*cos(a), y + d, z0), (x + w*cos(a), y + d, z0 + lift + w*sin(a)), (x + w*cos(a), y, z0 + lift + w*sin(a))], ink)
    s.face([(x, y + d, z0), (x + w*cos(a), y + d, z0), (x + w*cos(a), y + d, z0 + lift + w*sin(a)), (x, y + d, z0 + lift)], ink)
    for k in range(1, pages):
        hh = lift*k/pages
        s.line([(x + w*cos(a), y + d, z0 + hh + w*sin(a)*k/pages*0), (x, y + d, z0 + hh)], GUIDE)
        s.line([(x + w*cos(a), y + d, z0 + (lift + w*sin(a))*k/pages), (x + w*cos(a), y + 1, z0 + (lift + w*sin(a))*k/pages)], GUIDE)
    left = F(s, (lx, y + d, lz), (cos(a), 0, -sin(a)), (0, -1, 0))
    right = F(s, (x, y + d, z0 + lift), (cos(a), 0, sin(a)), (0, -1, 0))
    left.face([(0, 0), (w, 0), (w, d), (0, d)], ink)
    right.face([(0, 0), (w, 0), (w, d), (0, d)], ink)
    return left, right


def bubble_outline(w, h, r=None, tail_at=.22, tail=10, left=True):
    """A speech-bubble outline with a tail on its bottom edge, origin at the lower left."""
    r = r or min(w, h)*.32
    body = rounded(0, 0, w, h, r)
    tx = w*tail_at if left else w*(1 - tail_at)
    k = min(range(len(body)), key=lambda i: (abs(body[i][1]) > .3, abs(body[i][0] - (tx + 7))))
    if left:
        notch = [(tx + 7, 0), (tx - 3, -tail), (tx, 0)]
    else:
        notch = [(tx + 7, 0), (tx + 10, -tail), (tx, 0)]
    return body[:k + 1] + notch + body[k + 1:]


def bubble_plate(s, f, w, h, depth=3, ink=EDGE, left=True, tail=9):
    """A thick speech bubble standing on frame `f`; returns the frame of its face."""
    f.plate(bubble_outline(w, h, left=left, tail=tail), depth, ink)
    return f


def pin(s, x, y, z, r=11, h=None, ink=EDGE):
    """A map pin standing on the ground: a tapered body on the x-z plane with thickness."""
    f = front(s, x, y, z)
    pts = [(0, 0)]
    for a in range(-38, 219, 8):
        pts.append((r*cos(radians(a)), r*2.1 + r*sin(radians(a))))
    f.plate(pts, r*.45, ink)
    f.circle(0, r*2.1, r*.4, ink)
    s.ellipse(x, y - r*.22, z, r*.55, r*.55, GUIDE)
    return f


def bell(s, x, y, z, r=34, h=46, ink=EDGE, clapper=True):
    """A notification bell: a flared turned body on a lip with a clapper below."""
    from scenes.redraws._sf import turned
    if clapper:
        s.disk(x, y, z, r*.18, r*.18, r*.12)
    body = [(r, z + 4), (r*1.02, z + 6), (r*.82, z + h*.3), (r*.62, z + h*.72), (r*.48, z + h*.92), (r*.12, z + h)]
    turned(s, [(rad, hh - z) for rad, hh in body], x, y, z + r*.12, ink, steps=5)
    s.ellipse(x, y, z + r*.12 + 6, r*.96, r*.96, DETAIL, -60, 150)
    s.disk(x, y, z + r*.12 + h, r*.1, r*.1, 4)


def door(s, x, y, z, w=34, h=62, ajar=0, ink=EDGE):
    """A doorway in a front wall at (x, y), with a door leaf swung open by `ajar` degrees
    toward the viewer about its left hinge. Draw after the wall."""
    f = front(s, x, y, z)
    f.rect(0, 0, w, h, 0, EDGE)
    if ajar:
        f.face([(0, 0), (w, 0), (w, h), (0, h)], EDGE)
        f.line([(1.5, 1.5), (w - 1.5, h - 1.5)], GUIDE)
        # the leaf swings a quarter turn toward the viewer and lies on the y-z plane
        lf = F(s, (x, y + w*.9, z), (0, -1, 0), (0, 0, 1))
        lf.plate(rr(w*.9, h, 1), 2.5, EDGE)
        lf.circle(w*.9 - 5, h*.5, 1.4, DETAIL)
        return f, lf
    f.circle(w - 5, h*.5, 1.4, DETAIL)
    return f, None


def keyboard_keys(f, x, y, cols, rows, size=6, gap=1.4, lift=1.4, focus=None):
    """A grid of raised keys on frame `f`; `focus` (col, row) is pressed and drawn bold."""
    for j in range(rows - 1, -1, -1):
        for i in range(cols):
            if focus == (i, j):
                f.at(0, 0, -.8).key(x + i*(size + gap), y + j*(size + gap), size, size, lift, 1.2, BOLD)
            else:
                f.key(x + i*(size + gap), y + j*(size + gap), size, size, lift, 1.2)


def avatar(f, x, y, size, ink=DETAIL):
    """A head-and-shoulders silhouette printed on a face."""
    f.circle(x, y + size*.28, size*.22, ink)
    f.line([(x + size*.44*cos(radians(a)), y - size*.28 + size*.44*sin(radians(a))) for a in range(10, 171, 10)], ink)


def star(f, x, y, r, ink=BOLD):
    f.loop([((r if i % 2 == 0 else r*.42)*cos(radians(90 + 36*i)) + x,
             (r if i % 2 == 0 else r*.42)*sin(radians(90 + 36*i)) + y) for i in range(10)], ink)


def cross(f, x, y, size, ink=BOLD):
    """A medical cross outline centred at (x, y)."""
    a, b = size*.18, size*.5
    f.loop([(x - a, y - b), (x + a, y - b), (x + a, y - a), (x + b, y - a), (x + b, y + a), (x + a, y + a),
            (x + a, y + b), (x - a, y + b), (x - a, y + a), (x - b, y + a), (x - b, y - a), (x - a, y - a)], ink)


def wave(f, x, y, w, amp, n=24, cycles=3, ink=DETAIL, env=True):
    pts = []
    for i in range(n*cycles + 1):
        t = i/(n*cycles)
        e = sin(t*3.14159) if env else 1
        pts.append((x + w*t, y + amp*e*sin(t*cycles*6.2832)*(.6 + .4*sin(t*23))))
    f.line(pts, ink)


def bars(f, x, y, heights, w=2.2, gap=1.6, ink=DETAIL):
    """A waveform as a row of mirrored vertical bars."""
    for i, hgt in enumerate(heights):
        u = x + i*(w + gap)
        f.line([(u, y - hgt/2), (u, y + hgt/2)], ink)


def checkbox(f, x, y, size=6, checked=False, ink=DETAIL, mark=BOLD):
    f.rect(x, y, size, size, 1.2, ink)
    if checked:
        f.line([(x + size*.2, y + size*.5), (x + size*.42, y + size*.25), (x + size*.82, y + size*.8)], mark)


def house_mark(f, x, y, size, ink=DETAIL):
    """A small house pictogram printed on a face."""
    w = size
    f.loop([(x, y), (x + w, y), (x + w, y + w*.6), (x + w/2, y + w), (x, y + w*.6)], ink)
    f.rect(x + w*.4, y, w*.2, w*.35, 0, ink)




def magnifier(s, f, x, y, r, handle=(1, -1), length=None, ink=EDGE):
    """A magnifying glass on frame `f`: a thick rim around a clear lens, and a handle."""
    hx, hy = _unit((handle[0], handle[1], 0))[:2]
    length = length or r*1.3
    a, b = (x + hx*r*1.05, y + hy*r*1.05), (x + hx*(r + length), y + hy*(r + length))
    s.tube([f.p(*a), f.p(*b)], r*.14, ink)
    s.tube([f.p(x + r*cos(radians(t)), y + r*sin(radians(t))) for t in range(0, 361, 6)], r*.09, ink)


def pot(s, x, y, z, r=14, h=18, ink=EDGE):
    """A flower pot: a tapered turned body with a rolled rim. Returns the soil height."""
    from scenes.redraws._sf import turned
    turned(s, [(r*.72, 0), (r*.8, h*.5), (r*.9, h*.85), (r, h*.86), (r, h)], x, y, z, ink, steps=3)
    s.ellipse(x, y, z + h, r*.88, r*.88, DETAIL)
    return z + h - 1


def rope(s, a, b, sag=8, ink=EDGE, r=1.3):
    """A rope hanging between two points in a vertical plane."""
    pts = []
    for i in range(21):
        t = i/20
        pts.append(tuple(a[k] + (b[k] - a[k])*t for k in range(2)) + (a[2] + (b[2] - a[2])*t - sag*4*t*(1 - t),))
    s.tube(pts, r, ink)


def at_sign(f, x, y, r, ink=BOLD):
    """An at sign printed on a face."""
    f.circle(x, y, r*.4, ink)
    tail = [(x + r*.4, y + r*.42), (x + r*.4, y - r*.12)]
    tail += [(x + r*.65 + r*.25*cos(radians(t)), y - r*.12 + r*.25*sin(radians(t))) for t in range(180, 361, 15)]
    tail += [(x + r*cos(radians(t)), y + r*sin(radians(t))) for t in range(0, 300, 10)]
    f.line(tail, ink)


def tray(s, x, y, z, w, d, h, t=1.6, ink=EDGE):
    """An open-topped box (a drawer, a crate, a tray). Draws the opening and the inner walls;
    returns a function that draws the near outer walls and rim. Draw the contents in between."""
    s.face([(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)], ink)
    floor = z + t
    s.line([(x + t, y + t, z + h), (x + t, y + t, floor), (x + w - t, y + t, floor)], GUIDE)
    s.line([(x + t, y + t, floor), (x + t, y + d - t, floor)], GUIDE)

    def close():
        s.face([(x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)], ink)
        s.face([(x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h)], ink)
        s.line([(x + t, y + d - t, z + h), (x + w - t, y + d - t, z + h), (x + w - t, y + t, z + h)], DETAIL)
    return close


def stanchion(s, x, y, z, h=46, ink=EDGE):
    """A queue post: a round foot, a slim pole and a ball top. Returns the top point."""
    s.disk(x, y, z, 7, 7, 2.5, ink)
    post(s, x, y, z + 2.5, h, 1.6, ink)
    from scenes.redraws._sf import turned
    turned(s, [(.3, 0), (2.6, .6), (3.2, 2.6), (2.6, 4.6), (.3, 5.2)], x, y, z + h, ink, steps=3)
    return (x, y, z + h + 2)


def coin_mark(f, x, y, size, ink=BOLD):
    """A currency sign printed on face `f`."""
    from scenes.redraws._sf import currency
    currency(f.s, lambda u, v: f.p(x + u, y + v), size, ink)




def head_mark(f, x, y, size, ink=DETAIL):
    """Alias of `avatar` for modules that already define their own avatar helper."""
    avatar(f, x, y, size, ink)


def wheel(s, x, y, z, r, w=4, ink=EDGE, hub=True, axis="x"):
    """A wheel standing on the ground at (x, y, z+r); axis 'x' means it rolls along y."""
    f = side(s, x, y, z + r) if axis == "x" else front(s, x, y, z + r)
    f.plate(circ(0, 0, r), w, ink)
    f.circle(0, 0, r*.62, DETAIL)
    if hub:
        f.circle(0, 0, r*.2, EDGE)
    return f


def chat_phone(s, x=0, y=0, z=0, w=62, h=116):
    """A phone lying on the desk; returns its screen frame and size."""
    return phone(s, top(s, x, y + h, z), w, h, 5)


def tick(f, x, y, size, ink=BOLD, double=False):
    f.line([(x, y + size*.45), (x + size*.35, y), (x + size, y + size*.8)], ink)
    if double:
        f.line([(x + size*.5, y + size*.1), (x + size*.6, y), (x + size*1.4, y + size*.8)], ink)


def clock_face(f, x, y, r, ink=EDGE, hand=BOLD):
    f.circle(x, y, r, ink)
    f.line([(x, y + r*.7), (x, y), (x + r*.5, y - r*.25)], hand)




def notif_bell(s, x=0, y=0, z=0, k=1.0, ink=EDGE, clapper=True):
    """A notification bell: a flared turned body with a rolled lip, two bands, a crown loop
    and a clapper ball below the mouth. Returns the height of its lip."""
    from scenes.redraws._sf import turned
    if clapper:
        turned(s, [(.3, 0), (5*k, 1.5*k), (6*k, 5*k), (5*k, 8.5*k), (.3, 10*k)], x, y, z, ink, steps=3)
    z0 = z + 8*k
    prof = [(.5, 0), (34*k, 0), (35*k, 2*k), (33*k, 5*k), (28.5*k, 13*k), (25.5*k, 28*k), (24*k, 46*k), (19*k, 57*k),
            (10*k, 63*k), (.5, 64*k)]
    turned(s, [(r, h) for r, h in prof], x, y, z0, ink, steps=4)
    s.ellipse(x, y, z0 + 2.4*k, 34.6*k, 34.6*k, DETAIL, -45, 135)
    s.ellipse(x, y, z0 + 5*k, 33.2*k, 33.2*k, DETAIL, -45, 135)
    s.ellipse(x, y, z0 + 13*k, 28.7*k, 28.7*k, DETAIL, -45, 135)
    for a in range(-36, 130, 12):
        s.ellipse(x + 27.6*k*cos(radians(a)), y + 27.6*k*sin(radians(a)), z0 + 18*k, 1.1*k, 1.1*k, DETAIL)
    s.ellipse(x, y, z0 + 23*k, 26.5*k, 26.5*k, DETAIL, -45, 135)
    s.ellipse(x, y, z0 + 44*k, 24.3*k, 24.3*k, GUIDE, -45, 135)
    s.ellipse(x, y, z0 + 50*k, 22.6*k, 22.6*k, DETAIL, -45, 135)
    s.ellipse(x, y, z0 + 53*k, 21*k, 21*k, DETAIL, -45, 135)
    s.disk(x, y, z0 + 62.5*k, 6*k, 6*k, 3*k, ink)
    s.tube([(x + 6*k*cos(radians(a)), y, z0 + 66*k + 6*k*sin(radians(a))) for a in range(0, 181, 15)], 1.6*k, ink)
    return z0


def service_bell(s, x=0, y=0, z=0, ink=EDGE):
    """A desk service bell: a round base, a polished dome and a plunger."""
    from scenes.redraws._sf import turned
    s.disk(x, y, z, 44, 44, 6, ink)
    s.ellipse(x, y, z + 6, 40, 40, GUIDE)
    turned(s, [(.5, 0), (36, 0), (35, 6), (30, 16), (20, 24), (8, 27), (.5, 27.5)], x, y, z + 6, ink, steps=4)
    s.ellipse(x, y, z + 12, 34, 34, DETAIL, -40, 140)
    s.tube([(x, y, z + 33), (x, y, z + 40)], 2, ink)
    s.disk(x, y, z + 40, 6, 6, 3, ink)
    for a in (40, 160, 280):
        s.ellipse(x + 41*cos(radians(a)), y + 41*sin(radians(a)), z + 6, 1.4, 1.4, DETAIL) if False else None


__all__ = [name for name in dir() if not name.startswith("__")]
