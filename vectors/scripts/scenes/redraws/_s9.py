"""Isometric building blocks for slice s9 redraws.

Every surface here lies on an axis plane or tilts about one horizontal axis. A `Frame` maps
2-D artwork (u right, v up) onto such a plane; plates extrude along the plane's own normal,
so thickness never runs straight down the screen. Draw back to front: later layers hide
earlier ones.
"""
from math import cos, radians, sin

from shapely.geometry import MultiPoint, Polygon
from shapely.ops import unary_union

from geometry import BOLD, DETAIL, EDGE, GUIDE, oval, project, rounded
from scenes.redraws._kit import _strokes

VIEW = (1, 1, 1)


def _cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def _unit(v):
    n = sum(c*c for c in v) ** .5
    return tuple(c/n for c in v)


class Frame:
    """A plane through `o` spanned by unit vectors u (artwork right) and v (artwork up)."""

    def __init__(self, s, o, u, v):
        self.s, self.o, self.u, self.v = s, tuple(o), _unit(u), _unit(v)
        n = _unit(_cross(self.u, self.v))
        self.n = n if sum(a*b for a, b in zip(n, VIEW)) >= 0 else tuple(-c for c in n)

    def p(self, a, b, w=0):
        return tuple(self.o[i] + a*self.u[i] + b*self.v[i] + w*self.n[i] for i in range(3))

    def at(self, a=0, b=0, w=0):
        """The same plane moved: origin to (a, b), lifted w along the normal."""
        return Frame(self.s, self.p(a, b, w), self.u, self.v)

    # printed marks ------------------------------------------------------------------
    def line(self, pts, ink=DETAIL, dashed=False):
        self.s.line([self.p(*q) for q in pts], ink, dashed)

    def loop(self, pts, ink=DETAIL, dashed=False):
        pts = list(pts)
        self.line(pts + pts[:1], ink, dashed)

    def rect(self, x, y, w, h, r=1.5, ink=DETAIL, dashed=False):
        self.loop(rounded(x, y, w, h, r) if r else [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], ink, dashed)

    def circle(self, x, y, r, ink=DETAIL, a0=0, a1=360):
        pts = oval(x, y, r, r, a0, a1, 48)
        self.line(pts, ink)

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

    def face(self, pts, ink=EDGE):
        """An opaque flat panel lying in the plane (no thickness)."""
        self.s.face([self.p(*q) for q in pts], ink)

    # solids ---------------------------------------------------------------------------
    def plate(self, outline, depth, ink=EDGE, rim_ink=None):
        """Extrude `outline` by `depth` behind the plane (along -normal). The front face is the
        plane itself, so marks printed afterwards sit on it."""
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
        self.s.line(front + front[:1], rim_ink or ink)
        return self

    def raised(self, outline, h, ink=EDGE):
        """A plate standing proud of this plane by h; returns its top frame."""
        top = self.at(0, 0, h)
        top.plate(outline, h, ink)
        return top

    def key(self, x, y, w, h, lift=1.6, r=1.4, ink=EDGE):
        """A small raised key or tile."""
        return self.raised(rounded(x, y, w, h, r), lift, ink)


def front(s, x=0, y=0, z=0):
    """x-z plane facing the viewer's lower left (+y)."""
    return Frame(s, (x, y, z), (1, 0, 0), (0, 0, 1))


def side(s, x=0, y=0, z=0):
    """y-z plane facing the viewer's lower right (+x); artwork runs toward -y."""
    return Frame(s, (x, y, z), (0, -1, 0), (0, 0, 1))


def top(s, x=0, y=0, z=0):
    """The ground plane; u runs along +x, v away along -y."""
    return Frame(s, (x, y, z), (1, 0, 0), (0, -1, 0))


def top_y(s, x=0, y=0, z=0):
    """The ground plane read the other way: u runs along -y, v along -x."""
    return Frame(s, (x, y, z), (0, -1, 0), (-1, 0, 0))


def lean(s, x=0, y=0, z=0, tilt=20):
    """A plane facing +y that leans back by `tilt` degrees from upright (an easel, a lid)."""
    t = radians(tilt)
    return Frame(s, (x, y, z), (1, 0, 0), (0, -sin(t), cos(t)))


def lean_x(s, x=0, y=0, z=0, tilt=20):
    """A plane facing +x that leans back by `tilt` degrees from upright."""
    t = radians(tilt)
    return Frame(s, (x, y, z), (0, -1, 0), (-sin(t), 0, cos(t)))


# turned and rolled solids -------------------------------------------------------------
def rod(s, a, b, r, ink=EDGE, caps=True):
    """A cylinder between points a and b along one axis, with an elliptical end cap."""
    axis = max(range(3), key=lambda i: abs(b[i] - a[i]))
    others = [i for i in range(3) if i != axis]

    def ring(c):
        out = []
        for k in range(48):
            t = radians(360*k/48)
            q = list(c)
            q[others[0]] += r*cos(t)
            q[others[1]] += r*sin(t)
            out.append(tuple(q))
        return out
    ra, rb = ring(a), ring(b)
    hull = MultiPoint([project(q) for q in ra + rb]).convex_hull
    s.layers.append((hull.boundary, hull, ink))
    if caps:
        # the visible cap is the end nearer the viewer
        near = rb if sum(b) > sum(a) else ra
        s.line(near + near[:1], ink)
    return ra, rb


def cylinder(s, x, y, z, r, h, ink=EDGE):
    """Upright cylinder with its top rim."""
    s.disk(x, y, z, r, r, h, ink)
    s.ellipse(x, y, z + h, r, r, ink)


def turned(s, profile, x=0, y=0, z=0, ink=EDGE):
    from scenes.redraws._sf import turned as _turned
    return _turned(s, profile, x, y, z, ink)


def disc_on(frame, x, y, r, depth, ink=EDGE):
    """A round plate on any frame (a clock face, a dial, a coin)."""
    pts = oval(x, y, r, r, 0, 360, 56)[:-1]
    return frame.plate(pts, depth, ink)


# reusable objects ---------------------------------------------------------------------
def monitor(s, x=0, y=0, z=0, w=110, h=70, depth=5, stand=True):
    """A desktop display on a foot; returns the screen frame (origin lower left of glass)."""
    if stand:
        s.box(x + w/2 - 22, y - depth - 14, z, 44, 24, 3, 3)
        s.box(x + w/2 - 5, y - depth - 6, z + 3, 10, 5, 24, 1)
    lift = 22 if stand else 0
    face = front(s, x, y, z + lift)
    face.plate(rounded(0, 0, w, h, 4), depth)
    face.rect(4, 4, w - 8, h - 8, 2, DETAIL)
    return face.at(4, 4)


def laptop(s, x=0, y=0, z=0, w=112, d=74, h=72, tilt=12):
    """An open laptop: keyboard deck on the ground and a lid leaning back. Returns (deck, screen)."""
    deck = top(s, x, y + d, z + 3)
    s.box(x, y, z, w, d, 3, 4)
    deck.rect(10, 30, w - 20, d - 36, 1.5, DETAIL)
    for j in range(4):
        for i in range(12):
            kw = (w - 24)/12
            deck.rect(12 + i*kw, 32 + j*((d - 40)/4), kw - 1.6, (d - 40)/4 - 1.6, .6, DETAIL)
    deck.rect(w/2 - 16, 6, 32, 18, 1.5, DETAIL)
    lid = Frame(s, (x, y, z + 3), (1, 0, 0), (0, -sin(radians(tilt)), cos(radians(tilt))))
    lid.plate(rounded(0, 0, w, h, 4), 3)
    lid.rect(5, 5, w - 10, h - 10, 2, DETAIL)
    return deck, lid.at(5, 5)


def phone(frame, w=46, h=88, depth=5, ink=EDGE):
    """A phone body on a frame; returns the glass frame."""
    frame.plate(rounded(0, 0, w, h, 8), depth, ink)
    frame.rect(3, 3, w - 6, h - 6, 6, DETAIL)
    frame.line([(w/2 - 6, h - 6), (w/2 + 6, h - 6)], DETAIL)
    return frame.at(3, 3)


def cloud_outline(w=90, h=52, n=10):
    """A flat-bottomed cloud silhouette, origin lower left."""
    bumps = [(.18, .28, .26), (.42, .52, .30), (.70, .38, .26), (.88, .22, .14)]
    pts = [(0, h*.16)]
    for a in range(200, 271, 10):
        pts.append((h*.16 + h*.16*cos(radians(a)), h*.16 + h*.16*sin(radians(a))))
    pts = [(h*.16 + h*.16*cos(radians(a)), h*.16 + h*.16*sin(radians(a))) for a in range(90, 271, 10)]
    pts += [(w - h*.16 + h*.16*cos(radians(a)), h*.16 + h*.16*sin(radians(a))) for a in range(-90, 91, 10)]
    shape = Polygon(pts).buffer(0)
    for cx, cy, r in bumps:
        shape = shape.union(Polygon(oval(w*cx, h*cy, h*r*1.25 if cx < .9 else h*r*1.2, h*r*1.25, 0, 360, 40)).buffer(0))
    shape = shape.union(Polygon([(h*.16, 0), (w - h*.16, 0), (w - h*.16, h*.32), (h*.16, h*.32)]))
    shape = shape.simplify(.15)
    return list(shape.exterior.coords)[:-1]


def bubble(w, h, r=8, tail_x=.25):
    """A speech-bubble outline with a tail at its lower left; origin lower left."""
    body = Polygon(rounded(0, 0, w, h, r)).union(Polygon([(w*tail_x, 2), (w*tail_x + 12, 2), (w*tail_x - 2, -10)]))
    return list(body.simplify(.05).exterior.coords)[:-1]


def ticket_outline(w=90, h=46, notch=5, stub=.72):
    """A ticket with half-round notches at the stub seam; origin lower left."""
    x = w*stub
    shape = Polygon(rounded(0, 0, w, h, 3))
    for cy in (0, h):
        shape = shape.difference(Polygon(oval(x, cy, notch, notch, 0, 360, 24)))
    return list(shape.exterior.coords)[:-1]


def post(s, x, y, z, h, r=2.4):
    rod(s, (x, y, z), (x, y, z + h), r)


def sign(s, x, y, z, w, h, depth=4, posts=1, post_h=60):
    """A sign board on one or two posts, facing +y; returns its face frame."""
    if posts == 1:
        post(s, x + w/2, y - depth/2, z, post_h + 4)
    else:
        for px in (x + w*.15, x + w*.85):
            post(s, px, y - depth/2, z, post_h + 4)
    face = front(s, x, y, z + post_h)
    face.plate(rounded(0, 0, w, h, 3), depth)
    return face


def arrow2(frame, pts, ink=BOLD, head=5):
    """An open chevron arrow along a polyline inside a frame."""
    frame.line(pts, ink)
    (ax, ay), (bx, by) = pts[-2], pts[-1]
    l = ((bx - ax)**2 + (by - ay)**2) ** .5
    ux, uy = (bx - ax)/l, (by - ay)/l
    leg = head*.8
    frame.line([(bx - leg*ux - leg*uy, by - leg*uy + leg*ux), (bx, by),
                (bx - leg*ux + leg*uy, by - leg*uy - leg*ux)], ink)


def hatch(frame, x, y, w, h, gap=4, ink=GUIDE):
    """Fine diagonal shading inside a rectangle on a frame (a dark surface)."""
    from shapely.geometry import LineString, box
    area = box(x, y, x + w, y + h)
    k = -h
    while k < w:
        seg = LineString([(x + k, y), (x + k + h, y + h)]).intersection(area)
        if not seg.is_empty and seg.length > .5:
            frame.line(list(seg.coords), ink)
        k += gap


def clock(frame, x, y, r, depth=4, hour=10, minute=10, ink=EDGE, hands=BOLD, ticks=True):
    """A round clock or dial standing proud of a frame; returns its face frame centred on the dial."""
    face = frame.at(0, 0, depth)
    disc_on(face, x, y, r, depth, ink)
    face.circle(x, y, r*.84, DETAIL)
    if ticks:
        for k in range(12):
            a = radians(90 - 30*k)
            q = .74 if k % 3 else .66
            face.line([(x + r*.8*cos(a), y + r*.8*sin(a)), (x + r*q*cos(a), y + r*q*sin(a))], DETAIL)
    ha, ma = radians(90 - 30*(hour % 12) - minute*.5), radians(90 - 6*minute)
    face.line([(x + r*.42*cos(ha), y + r*.42*sin(ha)), (x, y), (x + r*.62*cos(ma), y + r*.62*sin(ma))], hands)
    return face.at(x, y)


def ring_plate(frame, x, y, r, wall, depth, ink=EDGE):
    """A flat ring (a lens rim, a washer) on a frame; the opening stays see-through."""
    outer = [frame.p(*q) for q in oval(x, y, r, r, 0, 360, 56)[:-1]]
    hull = MultiPoint([project(q) for q in outer] +
                      [project(frame.p(*q, -depth)) for q in oval(x, y, r, r, 0, 360, 56)[:-1]]).convex_hull
    inner_f = Polygon([project(frame.p(*q)) for q in oval(x, y, r - wall, r - wall, 0, 360, 56)[:-1]])
    inner_b = Polygon([project(frame.p(*q, -depth)) for q in oval(x, y, r - wall, r - wall, 0, 360, 56)[:-1]])
    hole = inner_f.intersection(inner_b)
    body = hull.difference(hole)
    frame.s.layers.append((hull.boundary, body, ink))
    frame.s.line(outer + outer[:1], ink)
    frame.circle(x, y, r - wall, ink)


def magnifier(frame, x, y, r, angle=-45, handle=26, ink=EDGE):
    """A loupe lying in a frame: rim ring and a handle in the same plane."""
    from math import cos, radians, sin
    a = radians(angle)
    ux, uy = cos(a), sin(a)
    start = (x + r*ux, y + r*uy)
    end = (x + (r + handle)*ux, y + (r + handle)*uy)
    w = 3.2
    frame.plate([(start[0] - w*uy, start[1] + w*ux), (end[0] - w*uy, end[1] + w*ux),
                 (end[0] + w*uy, end[1] - w*ux), (start[0] + w*uy, start[1] - w*ux)], 3, ink)
    ring_plate(frame, x, y, r, 3.4, 3, ink)


def accordion(s, x=0, y=0, z=0, n=4, w=34, d=96, rise=7):
    """A fold-out map lying on the ground: n panels hinged on fold lines that run along y.

    Returns (frames, at) where at(u, v) maps a position across the whole unfolded sheet to its
    panel frame and local point, so a printed route runs on across the folds."""
    from math import atan2, hypot
    frames = []
    for i in range(n):
        z0, z1 = (z, z + rise) if i % 2 == 0 else (z + rise, z)
        run = (w**2 - rise**2) ** .5
        o = (x + i*run, y + d, z0)
        frames.append(Frame(s, o, (run, 0, z1 - z0), (0, -1, 0)))
    for i, f in enumerate(frames):
        f.plate([(0, 0), (w, 0), (w, d), (0, d)], .8)

    def at(u, v):
        i = min(int(u // w), n - 1)
        return frames[i], (u - i*w, v)
    return frames, at


def route(at, pts, ink=EDGE, dashed=False):
    """Print a polyline in unfolded-sheet coordinates across accordion panels."""
    dense = []
    for (a, b), (c, d) in zip(pts, pts[1:]):
        steps = max(2, int(((c - a)**2 + (d - b)**2) ** .5 / 2))
        dense += [(a + (c - a)*k/steps, b + (d - b)*k/steps) for k in range(steps)]
    dense.append(pts[-1])
    run, cur = [], None
    for u, v in dense:
        f, q = at(u, v)
        if f is not cur and run:
            cur.line(run, ink, dashed)
            run = [cur_q] if False else []
        cur = f
        run.append(q)
    if run:
        cur.line(run, ink, dashed)


def barcode(frame, x, y, w, h, ink=DETAIL):
    widths = [1, 2, 1, 1, 3, 1, 2, 1, 1, 2, 3, 1, 1, 2, 1, 3, 1, 2]
    k = 0
    i = 0
    while k < w:
        if i % 2 == 0:
            frame.line([(x + k, y), (x + k, y + h)], ink)
        k += widths[i % len(widths)]*.9
        i += 1


def ticket(s, x, y, z=0, w=110, h=50, ink=EDGE, stub=.72, stub_lift=0):
    """A thick admission ticket lying flat: notched seam, dashed perforation, barcode on the stub.
    Returns (body frame, stub frame); both read with u along x and v away from the viewer."""
    seam = w*stub
    body = top(s, x, y + h, z)
    shape = Polygon(rounded(0, 0, seam, h, 3))
    for cy in (0, h):
        shape = shape.difference(Polygon(oval(seam, cy, 5, 5, 0, 360, 24)))
    body.plate(list(shape.exterior.coords)[:-1], 2.2, ink)
    st = Frame(s, body.p(seam, 0, stub_lift), body.u, body.v)
    sh = Polygon(rounded(0, 0, w - seam, h, 3))
    for cy in (0, h):
        sh = sh.difference(Polygon(oval(0, cy, 5, 5, 0, 360, 24)))
    st.plate(list(sh.exterior.coords)[:-1], 2.2, ink)
    st.line([(0, 6), (0, h - 6)], DETAIL, dashed=True)
    barcode(st, 6, 6, w - seam - 12, 10)
    st.rules(6, h - 8, [w - seam - 16, w - seam - 22], 5, GUIDE)
    body.rect(5, 5, seam - 12, h - 10, 2, GUIDE)
    return body, st


def clipboard(s, x=0, y=0, z=0, w=86, h=112, tilt=14, ink=EDGE):
    """A clipboard leaning back on its own easel leg, with a sheet under a metal clip. Returns the sheet frame."""
    board = Frame(s, (x, y, z), (1, 0, 0), (0, -sin(radians(tilt)), cos(radians(tilt))))
    leg = Frame(s, board.p(w*.3, h*.7, -3), (1, 0, 0), (0, sin(radians(tilt + 30)), -cos(radians(tilt + 30))))
    board.plate(rounded(0, 0, w, h, 5), 3, ink)
    sheet = board.at(0, 0, 0)
    sheet.raised([(6, 6), (w - 6, 6), (w - 6, h - 14), (6, h - 14)], .6, EDGE)
    paper = board.at(0, 0, .6)
    clip = paper.raised(rounded(w/2 - 18, h - 20, 36, 14, 3), 2.4, EDGE)
    clip.raised(rounded(w/2 - 10, h - 6, 20, 8, 3), 1.6, EDGE)
    clip.circle(w/2 - 12, h - 13, 1.4, DETAIL)
    clip.circle(w/2 + 12, h - 13, 1.4, DETAIL)
    return paper


def calendar(s, x=0, y=0, z=0, w=120, h=88, tilt=16, cols=7, rows=4, ink=EDGE):
    """A ring-bound desk calendar: a leaning page block, a back support and wire rings on top.
    Returns (page frame, cell function) where cell(c, r) gives the lower-left of a day cell."""
    t = radians(tilt)
    depth_top = h*sin(t)
    back = Frame(s, (x, y - depth_top - h*.55, z), (1, 0, 0), (0, h*.55, h*cos(t)))
    L = ((h*.55)**2 + (h*cos(t))**2) ** .5
    back.plate([(0, 0), (w, 0), (w, L), (0, L)], 2)
    s.box(x - 2, y - depth_top - h*.6, z, w + 4, depth_top + h*.6 + 4, 2, 1)
    page = Frame(s, (x, y, z + 2), (1, 0, 0), (0, -sin(t), cos(t)))
    page.plate([(0, 0), (w, 0), (w, h), (0, h)], 4, ink)
    page.rect(4, h - 20, w - 8, 12, 1.5, DETAIL)
    gw, gh = (w - 8)/cols, (h - 28)/rows
    page.grid(4, 4, w - 8, h - 28, cols, rows, DETAIL)
    for k in range(6):
        rx = 10 + k*(w - 20)/5
        ring = [page.p(rx, h, 0)]
        for a in range(-60, 241, 15):
            ring.append(page.p(rx + 0, h + 6 + 5*sin(radians(a)), -2 + 5*cos(radians(a))))
        s.line(ring, EDGE)
    return page, lambda c, r: (4 + c*gw, 4 + (rows - 1 - r)*gh, gw, gh)


def smartphone(s, x=0, y=0, z=0, w=50, h=96, depth=7, ink=EDGE):
    """An upright smartphone on a small stand, facing +y. Returns the glass frame (origin lower left)."""
    s.box(x - 6, y - depth - 14, z, w + 12, 30, 5, 4)
    s.box(x + 4, y - depth - 12, z + 5, w - 8, 6, 10, 1)
    body = front(s, x, y, z + 5)
    body.plate(rounded(0, 0, w, h, 9), depth, ink)
    body.rect(3, 3, w - 6, h - 6, 7, DETAIL)
    body.rect(w/2 - 8, h - 9, 16, 4, 2, DETAIL)
    for zz, l in ((h*.72, 10), (h*.58, 7)):
        s.box(x + w, y - depth*.7, z + 5 + zz - l, 1.2, depth*.4, l, .3)
    return body.at(3, 3)


def watch(s, x=0, y=0, z=0, w=46, h=54, ink=EDGE):
    """A smartwatch standing upright on its strap loop, facing +y. Returns the screen frame."""
    for z0, z1 in ((z - 34, z), (z + h, z + h + 34)):
        f = front(s, x + 8, y - 6, z0)
        f.plate([(0, 0), (w - 16, 0), (w - 16, z1 - z0), (0, z1 - z0)], 3)
        for k in range(1, 5):
            f.line([(3, (z1 - z0)*k/5), (w - 19, (z1 - z0)*k/5)], GUIDE)
    body = front(s, x, y, z)
    body.plate(rounded(0, 0, w, h, 12), 12, ink)
    rod(s, (x + w, y - 6, z + h*.62), (x + w + 4, y - 6, z + h*.62), 3.6)
    body.rect(4, 4, w - 8, h - 8, 9, DETAIL)
    return body.at(4, 4)


def browser(screen, w, h, sidebar=True):
    """Window chrome and quiet page furniture on a screen frame (origin lower left)."""
    screen.line([(0, h - 9), (w, h - 9)], DETAIL)
    for i in range(3):
        screen.circle(5 + i*5, h - 4.5, 1.2, DETAIL)
    screen.rect(22, h - 7, w*.45, 5, 2.5, GUIDE)
    if sidebar:
        screen.line([(w*.24, 0), (w*.24, h - 9)], GUIDE)
        screen.rules(4, h - 16, [w*.16, w*.12, w*.15, w*.1], 6, GUIDE)


def arc_pts(cx, cy, r, a0, a1, n=32):
    return [(cx + r*cos(radians(a0 + (a1 - a0)*i/n)), cy + r*sin(radians(a0 + (a1 - a0)*i/n))) for i in range(n + 1)]


__all__ = ["BOLD", "DETAIL", "EDGE", "GUIDE", "Frame", "arc_pts", "arrow2", "bubble", "cloud_outline",
           "clock", "cylinder", "disc_on", "accordion", "barcode", "browser", "calendar", "clipboard", "smartphone", "ticket", "watch", "hatch", "route", "magnifier", "ring_plate", "front", "laptop", "lean", "lean_x", "monitor", "phone", "post", "rod",
           "side", "sign", "ticket_outline", "top", "top_y", "turned"]
