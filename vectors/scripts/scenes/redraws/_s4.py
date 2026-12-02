"""Real objects for the s4 redraws, built only on the isometric planes.

Every surface here lies on the ground (x-y), the left wall (x-z, facing +y), the right wall
(y-z, facing +x), or tilts about one horizontal axis like a laptop lid or an easel. Each
builder draws one recognisable object and returns the face mappings a figure prints on.
Mappings take (u, v): u to the right, v up, on the face as the viewer reads it.
"""
from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE, GUIDE, oval, rounded, surface_normal
from scenes.redraws._kit import _strokes, badge, warning
from scenes.redraws._sf import arc, capsule, plane, plate, smooth, squircle, turned


# ---- planes -------------------------------------------------------------------------------------

def F(x=0, y=0, z=0):
    """Left wall: the x-z plane facing +y (the viewer's lower left). u runs along +x."""
    return plane((x, y, z), (1, 0, 0), (0, 0, 1))


def R(x=0, y=0, z=0):
    """Right wall: the y-z plane facing +x (the viewer's lower right). u runs along -y."""
    return plane((x, y, z), (0, -1, 0), (0, 0, 1))


def G(x=0, y=0, z=0):
    """Ground: u along +x, v along -y, so artwork reads upright from the viewer's side."""
    return plane((x, y, z), (1, 0, 0), (0, -1, 0))


def lean(x=0, y=0, z=0, angle=15):
    """A left-wall plane leaning back by `angle` degrees about its lower (x) edge."""
    a = radians(angle)
    return plane((x, y, z), (1, 0, 0), (0, -sin(a), cos(a)))


def lean_r(x=0, y=0, z=0, angle=15):
    """A right-wall plane leaning back by `angle` degrees about its lower (y) edge."""
    a = radians(angle)
    return plane((x, y, z), (0, -1, 0), (-sin(a), 0, cos(a)))


def sub(at, du, dv):
    """The same face with its origin moved to (du, dv)."""
    return lambda u, v: at(u + du, v + dv)


# ---- printing on a face ---------------------------------------------------------------------------

def path(s, at, pts, ink=DETAIL, dashed=False):
    s.line([at(u, v) for u, v in pts], ink, dashed)


def loop(s, at, pts, ink=DETAIL, dashed=False):
    pts = list(pts)
    s.line([at(u, v) for u, v in pts + pts[:1]], ink, dashed)


def rect(s, at, u, v, w, h, r=2, ink=DETAIL, dashed=False):
    loop(s, at, rounded(u, v, w, h, r), ink, dashed)


def circle(s, at, u, v, r, ink=DETAIL, a0=0, a1=360):
    s.line([at(u + a, v + b) for a, b in oval(0, 0, r, r, a0, a1, count=48)], ink)


def lines(s, at, u, v, widths, gap=6, ink=DETAIL):
    for i, w in enumerate(widths):
        if w:
            s.line([at(u, v - gap*i), at(u + w, v - gap*i)], ink)


def mark(s, at, kind, u, v, r, ink=BOLD):
    """A state glyph from the kit printed on a face."""
    for stroke in _strokes(kind, r):
        s.line([at(u + a, v + b) for a, b in stroke], ink)


def slab(s, at, outline, depth, ink=EDGE, rim=True):
    """Extrude an outline on face `at` away from the viewer by `depth`."""
    n = surface_normal(at)
    return plate(s, at, outline, depth, tuple(-c for c in n), ink, rim)


def card(s, at, w, h, depth=3, r=4, ink=EDGE):
    slab(s, at, squircle(w, h, r), depth, ink)
    return at


def photo(s, at, u, v, w, h, ink=DETAIL, frame=True):
    """A landscape picture: frame, sun and two mountain ridges."""
    if frame:
        rect(s, at, u, v, w, h, 1.5, ink)
    circle(s, at, u + w*.74, v + h*.72, min(w, h)*.11, ink)
    path(s, at, [(u + 2, v + h*.18), (u + w*.32, v + h*.62), (u + w*.5, v + h*.36), (u + w*.64, v + h*.5),
                 (u + w - 2, v + h*.14)], ink)


def drop(s, at, u, v, r, ink=EDGE):
    """A water drop."""
    pts = [(u + r*cos(radians(a)), v + r*sin(radians(a))) for a in range(150, 391, 12)]
    loop(s, at, [(u, v + r*2.1)] + pts, ink)


def cross(s, at, u, v, r, ink=BOLD):
    t = r*.36
    loop(s, at, [(u - t, v - r), (u + t, v - r), (u + t, v - t), (u + r, v - t), (u + r, v + t), (u + t, v + t),
                 (u + t, v + r), (u - t, v + r), (u - t, v + t), (u - r, v + t), (u - r, v - t), (u - t, v - t)], ink)


def star(s, at, u, v, r, ink=BOLD):
    loop(s, at, [(u + (r if i % 2 == 0 else r*.42)*cos(radians(90 + 36*i)),
                  v + (r if i % 2 == 0 else r*.42)*sin(radians(90 + 36*i))) for i in range(10)], ink)


def person_mark(s, at, u, v, size, ink=DETAIL):
    """A portrait pictogram (head and shoulders) printed on an ID face."""
    circle(s, at, u, v + size*.3, size*.24, ink)
    path(s, at, arc(u, v - size*.5, size*.46, 160, 20, 20), ink)


def barcode(s, at, u, v, w, h, ink=DETAIL):
    widths = [1, 0, 2, 1, 0, 1, 2, 0, 1, 1, 0, 2, 1, 0, 1, 2, 1, 0, 1]
    step = w/len(widths)
    for i, k in enumerate(widths):
        if k:
            s.line([at(u + i*step, v), at(u + i*step, v + h)], ink)


def sparkle(s, at, u, v, r, ink=BOLD):
    pts = []
    for i in range(8):
        a = radians(90 + 45*i)
        k = r if i % 2 == 0 else r*.22
        pts.append((u + k*cos(a), v + k*sin(a)))
    loop(s, at, pts, ink)


def arrow2d(s, at, pts, ink=BOLD, head=5):
    """An open-chevron arrow printed on a face."""
    path(s, at, pts, ink)
    (ax, ay), (bx, by) = pts[-2], pts[-1]
    L = ((bx - ax)**2 + (by - ay)**2)**.5
    ux, uy = (bx - ax)/L, (by - ay)/L
    leg = head*.8
    path(s, at, [(bx - leg*ux - leg*uy, by - leg*uy + leg*ux), (bx, by), (bx - leg*ux + leg*uy, by - leg*uy - leg*ux)], ink)


# ---- containers -----------------------------------------------------------------------------------

def open_box(s, x, y, z, w, d, h, wall=2.5, floor=True, ink=EDGE):
    """An open-topped box with thick walls. Draws the back walls and floor now; returns a
    callback that draws the front walls, to be called after the contents."""
    s.box(x, y, z, w, wall, h, 1, ink)
    s.box(x, y, z, wall, d, h, 1, ink)
    if floor:
        s.face([(x, y, z + 1), (x + w, y, z + 1), (x + w, y + d, z + 1), (x, y + d, z + 1)], DETAIL)

    def front():
        s.box(x + w - wall, y, z, wall, d, h, 1, ink)
        s.box(x, y + d - wall, z, w, wall, h, 1, ink)
    return front


def tray(s, x, y, z, w, d, h=10, r=4):
    """A shallow tray drawn as one solid with an inner rim; returns the floor height."""
    s.box(x, y, z, w, d, h, r)
    s.line([(a, b, z + h) for a, b in rounded(x + 3, y + 3, w - 6, d - 6, max(r - 2, 1))] +
           [(x + 3 + (r - 2)*1.42 if r > 2 else x + 3, y + 3, z + h)], DETAIL)
    return z + h


def cabinet(s, x, y, w, d, h, rows, open_row=None, pull=34, z=0, contents=None, handle="bar"):
    """A cabinet whose drawers face +y; `open_row` slides out toward the viewer.

    `contents(s, x0, y0, z0, w, d)` fills the open drawer before its front is drawn."""
    s.box(x, y, z, w, d, h, 2)
    front = F(x, y + d, z)
    gap = 3
    dh = (h - gap*(rows + 1))/rows
    for i in range(rows):
        v = gap + i*(dh + gap)
        if i == open_row:
            rect(s, front, gap, v, w - 2*gap, dh, 1.5, GUIDE)
            continue
        rect(s, front, gap, v, w - 2*gap, dh, 1.5, DETAIL)
        if handle == "bar":
            rect(s, front, w/2 - 9, v + dh/2 - 1.6, 18, 3.2, 1.6, EDGE)
        else:
            rect(s, front, w/2 - 8, v + dh*.62, 16, 4, 1, DETAIL)
    if open_row is not None:
        v = gap + open_row*(dh + gap)
        dz = z + v
        y0, y1 = y + d - pull, y + d + pull*.6
        x0, x1 = x + gap + 1, x + w - gap - 1
        s.box(x0, y0, dz, x1 - x0, 3, dh - 2, 1)
        s.box(x0, y0, dz, 3, y1 - y0, dh - 2, 1)
        s.face([(x0, y0, dz + 1), (x1, y0, dz + 1), (x1, y1, dz + 1), (x0, y1, dz + 1)], GUIDE)
        if contents:
            contents(s, x0 + 3, y0 + 3, dz + 1, x1 - x0 - 6, y1 - y0 - 6)
        s.box(x1 - 3, y0, dz, 3, y1 - y0, dh - 2, 1)
        s.box(x0 - 1, y1, dz - 1, x1 - x0 + 2, 4, dh, 1.5, BOLD)
        fr = F(x0 - 1, y1 + 4, dz - 1)
        rect(s, fr, (x1 - x0)/2 - 9, dh/2 - 1.6, 20, 3.2, 1.6, BOLD)
    return front


def card_file(s, x, y, z, w, d, n=6, lifted=None, lift=16, tabs=True, front_cb=None):
    """A desk card file: an open box of upright index cards with staggered tabs.

    `lifted` raises one card above the others (the focal card)."""
    fr = open_box(s, x, y, z, w, d, 14, 2.5)
    step = (d - 10)/(n - 1)
    for i in range(n):
        cy = y + 5 + i*step
        up = lift if i == lifted else 0
        at = F(x + 5, cy, z + 3 + up)
        cw, ch = w - 10, 28
        outline = [(0, 0), (cw, 0), (cw, ch)]
        if tabs:
            t0 = 4 + (i % 3)*(cw - 22)/2
            outline += [(t0 + 16, ch), (t0 + 14, ch + 6), (t0 + 2, ch + 6), (t0, ch)]
        outline += [(0, ch)]
        slab(s, at, outline, .8, BOLD if i == lifted else EDGE)
        if i == lifted:
            lines(s, at, 6, ch - 8, [cw*.6, cw*.45, cw*.55], 5, DETAIL)
    if front_cb:
        front_cb()
    fr()
    rect(s, F(x, y + d, z), w/2 - 9, 5, 18, 5, 1.5, DETAIL)


# ---- documents ------------------------------------------------------------------------------------

def sheet(s, x, y, z, w, d, fold=10, depth=1.2, ink=EDGE):
    """A sheet of paper lying flat, its folded corner at the far right. Returns its ground face."""
    at = G(x, y + d, z)
    outline = [(0, 0), (w, 0), (w, d - fold), (w - fold, d), (0, d)] if fold else squircle(w, d, 1.5)
    slab(s, at, outline, depth, ink)
    if fold:
        path(s, at, [(w - fold, d), (w - fold, d - fold), (w, d - fold)], DETAIL)
    return at


def clipboard(s, x, y, z, w, d, clip_ink=EDGE):
    """A clipboard lying flat with a sheet under its clip; returns the sheet face."""
    board = G(x, y + d, z + 3)
    slab(s, board, squircle(w, d, 5), 3)
    page = sheet(s, x + 5, y + 5, z + 3.8, w - 10, d - 12, fold=0, depth=.8)
    s.box(x + w/2 - 13, y + 1, z + 3.8, 26, 10, 3.5, 2.5, clip_ink)
    s.box(x + w/2 - 6, y - 2, z + 4, 12, 4, 6, 2, clip_ink)
    return page


def book_open(s, x, y, z, w, d, thick=6):
    """An open book lying flat, spine along y at the middle. Returns (left, right) page faces."""
    s.box(x - 3, y - 2, z, w + 6, d + 4, 2, 3)
    half = w/2
    for i, (x0, sign) in enumerate(((x, 1), (x + half + 1, -1))):
        pts = []
        for k in range(13):
            t = k/12
            u = half*t - (1 if i else 0)
            bow = thick*(1 - (1 - t)**3) if i == 0 else thick*(1 - t**3)
            pts.append((x0 + u if i == 0 else x0 + u, bow))
        top = [(px, y, z + 2 + pz) for px, pz in pts]
        bottom = [(px, y + d, z + 2 + pz) for px, pz in pts]
        s.face(top + bottom[::-1])
        s.face([(px, y + d, z + 2) for px, _ in pts] + bottom[::-1], EDGE)
    left = G(x, y + d, z + 2 + thick)
    right = G(x + half + 1, y + d, z + 2 + thick)
    return left, right


def book_closed(s, x, y, z, w, d, h=10, ribbon=None):
    """A closed hardback lying flat; returns its cover face."""
    s.box(x, y, z, w, d, 2, 2)
    s.box(x + 2, y + 1, z + 2, w - 3, d - 2, h - 4, 1)
    for k in (.35, .65):
        s.line([(x + w - 1, y + 3, z + 2 + (h - 4)*k), (x + w - 1, y + d - 3, z + 2 + (h - 4)*k)], GUIDE)
        s.line([(x + 4, y + d - 1, z + 2 + (h - 4)*k), (x + w - 3, y + d - 1, z + 2 + (h - 4)*k)], GUIDE)
    s.box(x, y, z + h - 2, w, d, 2, 2)
    cover = G(x, y + d, z + h)
    s.line([cover(6, 2), cover(6, d - 2)], DETAIL)
    return cover


def book_standing(s, x, y, z, w, h, t=12):
    """A hardback standing upright, cover facing +y; returns the cover face."""
    s.box(x, y, z, w, t, h, 2)
    cover = F(x, y + t, z)
    s.line([cover(5, 2), cover(5, h - 2)], DETAIL)
    for k in (.3, .5, .7):
        s.line([(x + w, y + 2, z + h*k), (x + w, y + t - 2, z + h*k)], GUIDE)
    return cover


def folder(s, x, y, z, w, h, t=6, open_=0, tab_at=.12, sheets=2):
    """An upright file folder facing +y: back with a tab, sheets, front cover tilted open."""
    back = F(x, y, z)
    tab = [(0, 0), (w, 0), (w, h), (w*(tab_at + .32), h), (w*(tab_at + .28), h + 8), (w*tab_at + 4, h + 8),
           (w*tab_at, h)] + [(0, h)]
    slab(s, back, tab, 2)
    for i in range(sheets):
        page = F(x + 4 + i*2, y + 2 + i*1.2, z + 2)
        slab(s, page, squircle(w - 10, h - 4 - i*3, 1), .6, EDGE)
    cover = lean(x, y + t, z, -open_) if open_ else F(x, y + t, z)
    slab(s, cover, squircle(w, h*.86, 2), 2)
    return cover


def envelope(s, x, y, z, w, h, open_=True, letter=None, letter_ink=EDGE, t=3):
    """An upright envelope facing +y. With `open_`, its flap stands open above it and a letter of
    height `letter` rises out of the pocket. Returns (pocket face, letter face)."""
    if open_:
        flap = F(x, y - t, z + h)
        slab(s, flap, [(0, 0), (w, 0), (w/2, h*.6)], 1)
    s.box(x, y - t, z, w, t, h, 1.5)
    lf = None
    if letter:
        lf = F(x + 6, y + .6, z + 4)
        slab(s, lf, squircle(w - 12, letter, 1.5), .6, letter_ink)
    pocket = F(x, y + 1.5, z)
    slab(s, pocket, [(0, 0), (w, 0), (w, h*.72), (w/2, h*.34), (0, h*.72)], 1.5)
    path(s, pocket, [(0, 0), (w*.42, h*.28)], GUIDE)
    path(s, pocket, [(w, 0), (w*.58, h*.28)], GUIDE)
    if not open_:
        flap = F(x, y + 3.2, z)
        slab(s, flap, [(0, h), (w, h), (w/2, h*.4)], .8)
    return pocket, lf


def tag(s, at, w, h, depth=2, ink=EDGE, hole=True):
    """A shipping/luggage tag: rectangle with a clipped left end and an eyelet."""
    c = h*.32
    out = [(c, 0), (w, 0), (w, h), (c, h), (0, h - c), (0, c)]
    slab(s, at, out, depth, ink)
    if hole:
        circle(s, at, c*.9, h/2, h*.11, EDGE)
    return at


def ticket(s, at, w, h, depth=1.5, stub=.74, ink=EDGE):
    """A die-cut ticket with side notches at the stub perforation."""
    n = h*.14
    k = w*stub
    out = [(0, 0), (k - n, 0)] + [(k + n*cos(radians(a)), n*sin(radians(a))) for a in range(180, 361, 30)] + \
          [(w, 0), (w, h)] + [(k + n*cos(radians(a)), h + n*sin(radians(a))) for a in range(0, -181, -30)] + [(0, h)]
    slab(s, at, out, depth, ink)
    path(s, at, [(k, n + 2), (k, h - n - 2)], DETAIL, dashed=True)
    return at


# ---- devices --------------------------------------------------------------------------------------

def keyboard_keys(s, x, y, z, cols, rows, key=12, gap=2.6, bold=(), pressed=(), skip=(), wide=None, cap=4):
    """A grid of keycaps on a deck at height z. Keys are (col, row); row 0 is the far row."""
    wide = wide or {}
    for r in range(rows):
        c = 0
        while c < cols:
            span = wide.get((c, r), 1)
            if (c, r) not in skip:
                kx = x + c*(key + gap)
                ky = y + r*(key + gap)
                kw = key*span + gap*(span - 1)
                h = cap*.35 if (c, r) in pressed else cap
                ink = BOLD if (c, r) in bold else EDGE
                s.solid(rounded(kx, ky, kw, key, 2.4), z, h, rounded(kx + 1, ky + 1, kw - 2, key - 2, 2), ink)
            c += span


def keyboard(s, x, y, z=0, cols=10, rows=4, key=12, gap=2.6, bold=(), pressed=(), wide=None, skip=()):
    w = cols*(key + gap) + 8 - gap
    d = rows*(key + gap) + 8 - gap
    s.box(x, y, z, w, d, 6, 5)
    keyboard_keys(s, x + 4, y + 4, z + 6, cols, rows, key, gap, bold, pressed, skip, wide)
    return w, d


def laptop(s, x=0, y=0, w=120, d=78, h=78, angle=14, keys=True, z=0):
    """An open laptop: lid hinged at the back edge, keyboard deck and trackpad. Returns the screen face."""
    lid = lean(x, y + 2, z + 5, angle)
    slab(s, lid, squircle(w, h, 5), 3)
    screen = sub(lid, 5, 5)
    rect(s, lid, 5, 5, w - 10, h - 10, 2, DETAIL)
    s.box(x, y, z, w, d, 5, 5)
    deck = G(x, y + d, z + 5)
    if keys:
        kw = (w - 24)/12
        for r in range(4):
            for c in range(12):
                rect(s, deck, 12 + c*kw + .7, d - 12 - r*(kw + 1) - kw + 1.4, kw - 1.4, kw - 1.4, .8, DETAIL)
    rect(s, deck, w/2 - 18, 6, 36, 20, 2.5, DETAIL)
    return screen


def phone(s, x, y, z, w=44, h=86, t=5, on_ground=False):
    """A smartphone standing on its edge facing +y (or lying flat). Returns the screen face."""
    at = G(x, y + h, z + t) if on_ground else F(x, y + t, z)
    if on_ground:
        s.box(x, y, z, w, h, t, 7)
    else:
        slab(s, at, squircle(w, h, 7), t)
    rect(s, at, 3, 3, w - 6, h - 6, 5, DETAIL)
    rect(s, at, w/2 - 6, h - 8, 12, 2.6, 1.3, EDGE)
    return sub(at, 3, 3)


def tablet_stand(s, x, y, w=100, h=72, angle=18, t=4):
    """A tablet leaning back on a folding stand, screen facing +y. Returns the screen face."""
    a = radians(angle)
    leg = h*.55
    s.face([(x + w*.35, y - leg*sin(a)*.2, 0), (x + w*.65, y - leg*sin(a)*.2, 0),
            (x + w*.65, y - h*.6*sin(a), h*.6*cos(a)), (x + w*.35, y - h*.6*sin(a), h*.6*cos(a))], EDGE)
    s.box(x - 6, y - 6, 0, w + 12, 14, 4, 3)
    at = lean(x, y, 4, angle)
    slab(s, at, squircle(w, h, 6), t)
    rect(s, at, 5, 5, w - 10, h - 10, 3, DETAIL)
    return sub(at, 5, 5)


def monitor(s, x, y, w=112, h=70, t=5, lift=24):
    """A desktop monitor on a round-footed stand; returns the screen face."""
    turned(s, [(20, 0), (20, 3), (17, 4)], x + w/2, y - t - 6, 0, steps=2)
    s.box(x + w/2 - 5, y - t - 9, 3, 10, 5, lift, 2)
    at = F(x, y, lift)
    slab(s, at, squircle(w, h, 5), t)
    rect(s, at, 4, 4, w - 8, h - 8, 2, DETAIL)
    return sub(at, 4, 4)


def camera(s, x, y, z, w=60, d=34, h=40):
    """A compact camera with its lens toward +y; returns (body front face, lens centre)."""
    s.box(x + w*.62, y + 4, z + h, 14, d - 10, 5, 2)
    s.box(x, y, z, w, d, h, 6)
    front = F(x, y + d, z)
    cx, cz = w*.42, h*.48
    lens = F(x, y + d + 12, z)
    for r, ink in ((h*.36, EDGE),):
        slab(s, lens, [(cx + r*cos(radians(a)), cz + r*sin(radians(a))) for a in range(0, 360, 6)], 12, ink)
    circle(s, lens, cx, cz, h*.24, DETAIL)
    circle(s, lens, cx, cz, h*.12, BOLD)
    return front, lens


def mic(s, x, y, z=0, h=46, r=8):
    """A tabletop microphone: weighted base, stem and grille capsule."""
    turned(s, [(16, 0), (16, 3), (12, 5), (3, 6)], x, y, z, steps=2)
    s.tube([(x, y, z + 5), (x, y, z + h - r*1.6)], 1.6)
    turned(s, [(.1, h - r*1.6), (r*.8, h - r*1.5), (r, h - r*.8), (r, h + r*.6), (r*.75, h + r*1.4), (.1, h + r*1.7)],
           x, y, z, steps=4)
    for k in range(4):
        zz = z + h - r*.8 + k*r*.5
        s.line([(x + a, y + b, zz) for a, b in oval(0, 0, r, r, -45, 135, 24)], DETAIL)


def bottle(s, x, y, z, r=14, h=64, cap=10, ink=EDGE):
    turned(s, [(r*.9, 0), (r, 2), (r, h - 10), (r*.7, h - 3), (r*.55, h)], x, y, z, steps=3, ink=ink)
    turned(s, [(r*.6, h), (r*.6, h + cap), (r*.5, h + cap + 1)], x, y, z, steps=2, ink=ink)


def vial(s, x, y, z, r=6, h=34, level=.55, cap_ink=EDGE):
    turned(s, [(r*.6, 0), (r, 3), (r, h)], x, y, z, steps=2)
    s.line([(x + a, y + b, z + h*level) for a, b in oval(0, 0, r, r, -45, 135, 24)], DETAIL)
    s.disk(x, y, z + h, r + 1.2, r + 1.2, 6, cap_ink)


def mug(s, x, y, z, r=14, h=24):
    s.tube([(x + r - 1, y, z + h*.75), (x + r + 7, y, z + h*.7), (x + r + 7, y, z + h*.3), (x + r - 1, y, z + h*.25)], 2.2)
    turned(s, [(r*.92, 0), (r, 2), (r, h)], x, y, z, steps=2)
    s.ellipse(x, y, z + h, r - 2, r - 2, DETAIL)


def stopwatch(s, x, y, z, r=24, hand=40, ink=BOLD):
    """An upright stopwatch facing +y: thick round case, crown and hand. Returns its face."""
    s.tube([(x, y - 4, z + r*2), (x, y - 4, z + r*2 + 6)], 3)
    s.box(x - 6, y - 7, z + r*2 + 5, 12, 6, 4, 2)
    at = F(x, y, z + r)
    slab(s, at, oval(0, 0, r, r, count=64)[:-1], 8)
    circle(s, at, 0, 0, r*.82, DETAIL)
    for k in range(12):
        a = radians(90 - k*30)
        s.line([at(r*.72*cos(a), r*.72*sin(a)), at(r*.8*cos(a), r*.8*sin(a))], DETAIL)
    a = radians(90 - hand)
    s.line([at(0, 0), at(r*.66*cos(a), r*.66*sin(a))], ink)
    return at


def clock_face(s, at, u, v, r, h=60, m=0, ink=BOLD):
    circle(s, at, u, v, r, EDGE)
    for k in range(12):
        a = radians(90 - k*30)
        s.line([at(u + r*.78*cos(a), v + r*.78*sin(a)), at(u + r*.9*cos(a), v + r*.9*sin(a))], DETAIL)
    for ang, L in ((h, .5), (m, .74)):
        a = radians(90 - ang)
        s.line([at(u, v), at(u + r*L*cos(a), v + r*L*sin(a))], ink)


def dial(s, x, y, z=0, r=30, h=12, pointer=40, ticks=11, ink=BOLD):
    """A round knob on a base plate with a tick scale around it; `pointer` in degrees from the far end."""
    s.box(x - r - 14, y - r - 14, z, 2*r + 28, 2*r + 28, 5, 6)
    g = G(x, y, z + 5)
    for k in range(ticks):
        a = radians(200 - k*220/(ticks - 1))
        s.line([g(r*1.12*cos(a), r*1.12*sin(a)), g(r*1.3*cos(a), r*1.3*sin(a))], DETAIL)
    turned(s, [(r, 0), (r, h*.8), (r*.92, h)], x, y, z + 5, steps=2)
    top = G(x, y, z + 5 + h)
    a = radians(pointer)
    s.line([top(r*.2*cos(a), r*.2*sin(a)), top(r*.8*cos(a), r*.8*sin(a))], ink)
    return g


def padlock(s, x, y, z, w=46, h=38, t=14, open_=False, ink=EDGE, mark_=None):
    """A padlock facing +y with a round shackle; returns its body face."""
    r = w*.3
    mid = (x + w/2, y - t/2, z + h)
    lift = 12 if open_ else 0
    pts = [(mid[0] - r, mid[1], mid[2] - 3 + lift)]
    for i in range(0, 181, 10):
        a = radians(180 - i)
        pts.append((mid[0] + r*cos(a), mid[1], mid[2] + lift + r*.3 + r*sin(a)*1.05))
    pts.append((mid[0] + r, mid[1], mid[2] - 3 + (lift if not open_ else lift)))
    if open_:
        pts[-1] = (mid[0] + r, mid[1], mid[2] + lift - 2)
    s.tube(pts, w*.075, EDGE)
    body = F(x, y, z)
    slab(s, body, squircle(w, h, 7), t, ink)
    if mark_ is None:
        circle(s, body, w/2, h*.58, 3.6, BOLD)
        path(s, body, [(w/2, h*.5), (w/2, h*.3)], BOLD)
    return body


def key(s, x, y, z, length=70, bow=14, ink=EDGE, teeth=True):
    """A key lying flat on the ground pointing +x: round bow, shoulder and toothed blade."""
    s.ring(x, y, z, bow, bow, 3, bow*.45, ink)
    bx = x + bow - 1
    blade = [(bx, y - 4), (bx + length, y - 4), (bx + length + 4, y), (bx + length, y + 4)]
    if teeth:
        T = [(bx + length*.78, y + 4), (bx + length*.78, y + 9), (bx + length*.68, y + 9), (bx + length*.64, y + 6),
             (bx + length*.54, y + 9), (bx + length*.44, y + 9), (bx + length*.44, y + 4)]
        blade += T
    blade += [(bx + 6, y + 4), (bx + 6, y + 7), (bx, y + 7)]
    s.solid(blade, z, 3, ink=ink)
    s.line([(bx + 8, y, z + 3), (bx + length - 2, y, z + 3)], DETAIL)


def chain(s, x, y, z, n=3, L=40, W=20, r=3.4, inks=None, gap_at=None):
    """Interlocked chain links along +x, alternating flat on the ground and upright in the x-z plane."""
    inks = inks or [EDGE]*n
    step = L*.62
    for i in range(n):
        cx = x + i*step
        ring = capsule(L, W)
        if i == gap_at:
            ring = ring[:int(len(ring)*.42)] + [None] + ring[int(len(ring)*.58):]
        if i % 2 == 0:
            pts = [(cx + u, y + v - W/2, z + W/2) if (u, v) else None for u, v in [p if p else (0, 0) for p in ring]]
            pts = [(cx + p[0], y - W/2 + p[1], z + W/2) if p else None for p in ring]
        else:
            pts = [(cx + p[0], y, z + p[1]) if p else None for p in ring]
        runs, cur = [], []
        for p in pts:
            if p is None:
                runs.append(cur)
                cur = []
            else:
                cur.append(p)
        runs.append(cur)
        if len(runs) == 1:
            runs[0] = runs[0] + runs[0][:2]
        for run in runs:
            if len(run) > 1:
                s.tube(run, r, inks[i])


def chair(s, x, y, z=0, w=32, d=30, seat=28, back=30, face="+y", ink=EDGE):
    """A four-legged chair; its back is on the far side and it faces `face` (+y or +x)."""
    for lx, ly in ((x + 3, y + 3), (x + w - 3, y + 3), (x + 3, y + d - 3), (x + w - 3, y + d - 3)):
        s.box(lx - 1.6, ly - 1.6, z, 3.2, 3.2, seat, 1)
    s.box(x, y, z + seat, w, d, 4, 3, ink)
    if face == "+y":
        s.box(x, y, z + seat + 4, w, 4, back, 2, ink)
    elif face == "-y":
        s.box(x, y + d - 4, z + seat + 4, w, 4, back, 2, ink)
    else:
        s.box(x, y, z + seat + 4, 4, d, back, 2, ink)


def table(s, x, y, w, d, h=34, top=4):
    for lx, ly in ((x + 4, y + 4), (x + w - 8, y + 4), (x + 4, y + d - 8), (x + w - 8, y + d - 8)):
        s.box(lx, ly, 0, 4, 4, h - top, 1)
    s.box(x, y, h - top, w, d, top, 3)
    return G(x, y + d, h)


def magnifier(s, x, y, z, r=16, handle=26, ink=EDGE, face="F"):
    """An upright magnifier in the x-z plane (or y-z with face='R'), its handle running down-right."""
    at = F(x, y, z) if face == "F" else R(x, y, z)
    a = radians(-50)
    s.tube([at((r + 1)*cos(a), (r + 1)*sin(a)), at((r + handle)*cos(a), (r + handle)*sin(a))], 3.2, ink)
    ring = [(r*cos(radians(t)), r*sin(radians(t))) for t in range(0, 360, 6)]
    hole = [(r*.78*cos(radians(t)), r*.78*sin(radians(t))) for t in range(0, 360, 6)]
    from shapely.geometry import Polygon
    from geometry import project
    outer = Polygon([project(at(u, v)) for u, v in ring])
    s.layers.append((outer.boundary, outer.difference(Polygon([project(at(u, v)) for u, v in hole])), ink))
    loop(s, at, hole, DETAIL)
    return at


def map_fold(s, x, y, z, panels=3, w=40, d=78, rise=10, inks=None):
    """An accordion-folded map lying on the ground; panels tilt about their y-direction folds.
    Returns a list of panel faces (u across the panel, v away from the viewer)."""
    faces = []
    inks = inks or [EDGE]*panels
    for i in range(panels):
        x0 = x + i*w
        z0 = z + (rise if i % 2 else 0)
        z1 = z + (0 if i % 2 else rise)
        at = plane((x0, y + d, z0), (1, 0, (z1 - z0)/w), (0, -1, 0))
        s.face([at(0, 0), at(w, 0), at(w, d), at(0, d)], inks[i])
        s.line([(x0 + w, y + d, z1), (x0 + w, y + d, z1 - 1.4)], GUIDE)
        faces.append(at)
    return faces


def pin(s, x, y, z, r=11, ink=BOLD):
    """A map pin standing on its tip, its head in the x-z plane."""
    at = F(x, y, z)
    pts = [(0, 0)] + [(r*cos(radians(a)), r*2.1 + r*sin(radians(a))) for a in range(-35, 216, 8)]
    slab(s, at, pts, r*.5, ink)
    circle(s, at, 0, r*2.1, r*.4, ink)
    return at


def flag(s, x, y, z, h=50, w=26, ink=BOLD):
    s.disk(x, y, z, 7, 7, 3)
    s.tube([(x, y, z + 3), (x, y, z + h)], 1.4)
    at = F(x, y, z + h - 18)
    slab(s, at, [(0, 0), (w, 4), (w*.8, 10), (w, 16), (0, 18)], 1, ink)


def calendar(s, x, y, w=90, h=72, angle=16, rows=4, cols=5, bold=None, rings=5):
    """A tent desk calendar on its A-frame base; returns the front face and cell geometry."""
    a = radians(angle)
    back = plane((x, y - 2*h*sin(a), 0), (1, 0, 0), (0, sin(a), cos(a)))
    s.face([back(0, 0), back(w, 0), back(w, h), back(0, h)], EDGE)
    at = lean(x, y, 0, angle)
    slab(s, at, squircle(w, h, 3), 1.5)
    rect(s, at, 0, h - 16, w, 16, 1, DETAIL)
    for k in range(rings):
        u = w*(k + 1)/(rings + 1)
        top = at(u, h + 3)
        s.tube([at(u, h - 4), (top[0], top[1] - 2, top[2] + 2), (top[0], top[1] - 5, top[2])], 1.4)
    cw, ch = (w - 12)/cols, (h - 26)/rows
    for r in range(rows):
        for c in range(cols):
            ink = BOLD if bold == (c, r) else DETAIL
            rect(s, at, 6 + c*cw + 1, h - 22 - (r + 1)*ch + 1, cw - 2, ch - 2, 1, ink)
    return at, (6, h - 22, cw, ch)


def rack(s, x, y, w, d, h, shelves=3, post=3):
    """An open shelving rack with corner posts; returns the shelf heights."""
    zs = [6 + k*(h - 10)/(shelves - 1) for k in range(shelves)]
    for px, py in ((x, y), (x + w - post, y)):
        s.box(px, py, 0, post, post, h, .6)
    for z in zs:
        s.box(x, y, z, w, d, 3, 1)
    for px, py in ((x, y + d - post), (x + w - post, y + d - post)):
        s.box(px, py, 0, post, post, h, .6)
    return zs


def crate(s, x, y, z, w, d, h, slats=3):
    """A slatted produce crate; returns a callback that draws its front after the contents."""
    fr = open_box(s, x, y, z, w, d, h, 3)

    def front():
        fr()
        f = F(x, y + d, z)
        for k in range(1, slats):
            s.line([f(3, h*k/slats), f(w - 3, h*k/slats)], DETAIL)
        r_ = R(x + w, y + d, z)
        for k in range(1, slats):
            s.line([r_(3, h*k/slats), r_(d - 3, h*k/slats)], DETAIL)
    return front


def bubble_plate(s, at, w, h, depth=6, ink=EDGE, tail_left=True):
    """A speech bubble as a thick plate on a wall."""
    r = min(w, h)*.32
    body = squircle(w, h, r)
    tx = w*.24 if tail_left else w*.7
    k = min(range(len(body)), key=lambda i: (abs(body[i][1]) > .5, abs(body[i][0] - (tx + 9))))
    out = body[:k + 1] + [(tx + 9, 0), (tx - 3, -10), (tx, 0)] + body[k + 1:]
    slab(s, at, out, depth, ink)
    return at


def lift(at, k):
    """The same face moved k units toward the viewer along its normal."""
    n = surface_normal(at)
    return lambda u, v: tuple(c + k*d for c, d in zip(at(u, v), n))


def scanner(s, inp=4, out=0, jam=False, out_ink=EDGE):
    """A sheet-fed document scanner: sloped input tray at the back, a pull-out output ledge at the front.
    Returns (top sheet face of the input, top sheet face of the output or None, jammed sheet face or None)."""
    a = 28
    back = lean(10, 8, 26, a)
    slab(s, back, squircle(96, 54, 4), 2.5)
    top_in = None
    for i in range(inp):
        f = lift(sub(back, 8 + i*.6, 6 + i*1.2), 1.6 + i*1.8)
        slab(s, f, squircle(80, 44 - i*1.2, 1), .9)
        top_in = f
    s.box(0, 0, 0, 116, 72, 26, 7)
    top = G(0, 72, 26)
    rect(s, top, 12, 50, 92, 6, 2, DETAIL)
    rect(s, top, 82, 14, 22, 10, 2.5, DETAIL)
    circle(s, top, 18, 18, 3, EDGE)
    jf = None
    if jam:
        jf = lean(20, 70 - 14, 24, -62)
    s.box(10, 70, 8, 96, 34, 2.5, 2)
    top_out = None
    for i in range(out):
        f = G(18, 100 - i*.4, 10.5 + i*1.4)
        slab(s, f, squircle(80, 28, 1), 1.2, out_ink if i == out - 1 else EDGE)
        top_out = f
    return top_in, top_out


def stack_light(s, x, y, z=0, tiers=3, lit=None, r=12, h=14):
    """An industrial signal tower: base, pole and stacked lamp segments; `lit` tier is bold with rays."""
    s.disk(x, y, z, r + 6, r + 6, 5)
    s.tube([(x, y, z + 5), (x, y, z + 22)], 3)
    base = z + 22
    for i in range(tiers):
        ink = BOLD if i == lit else EDGE
        turned(s, [(r, base + i*h), (r, base + (i + 1)*h - 1)], x, y, 0, ink, steps=1)
        s.line([(x + a, y + b, base + (i + 1)*h - 1) for a, b in oval(0, 0, r, r, -45, 135, 24)], DETAIL)
    top = base + tiers*h
    turned(s, [(r, top - 1), (r*.8, top + 4), (.1, top + 6)], x, y, 0, steps=3)
    return base


def percent(s, at, u, v, r, ink=BOLD):
    circle(s, at, u - r*.5, v + r*.55, r*.28, ink)
    circle(s, at, u + r*.5, v - r*.55, r*.28, ink)
    path(s, at, [(u - r*.6, v - r*.9), (u + r*.6, v + r*.9)], ink)


def scope(s, x, y, w=120, d=70, h=80):
    """A bench instrument (oscilloscope style): case, screen with graticule, knobs. Returns the screen face."""
    s.box(x, y, 0, w, d, h, 5)
    for k in (.3, .7):
        s.box(x + w*k - 6, y + d, 0, 12, 6, 4, 1.5)
    f = F(x, y + d, 0)
    slab(s, F(x + 8, y + d + .1, 10), squircle(74, 60, 3), .1, DETAIL, rim=False)
    rect(s, f, 8, 10, 74, 60, 3, EDGE)
    for i in range(1, 6):
        path(s, f, [(8 + i*74/6, 14), (8 + i*74/6, 66)], GUIDE)
    for i in range(1, 4):
        path(s, f, [(12, 10 + i*15), (78, 10 + i*15)], GUIDE)
    for i, (u, v) in enumerate(((96, 58), (110, 58), (96, 40), (110, 40))):
        knob = F(x + u, y + d + 5, v)
        slab(s, knob, oval(0, 0, 4.5, 4.5, count=30)[:-1], 5)
        path(s, knob, [(0, 0), (0, 3.5)], DETAIL)
    for u in (93, 104, 115):
        circle(s, f, u - 2, 18, 3, EDGE)
    return sub(f, 8, 10)


def headset_on(s, x, y, z, R_=22, ink=EDGE):
    """Over-ear headphones resting upright in the y-z plane: band and two cups facing +-x."""
    band = [(x, y + R_*cos(radians(a)), z + 26 + R_*sin(radians(a))) for a in range(0, 181, 6)]
    s.box(x - 7, y - R_ - 6, z, 14, 12, 26, 5, ink)
    s.tube(band, 3, ink)
    s.box(x - 7, y + R_ - 6, z, 14, 12, 26, 5, ink)
    rect(s, R(x + 7, y + R_ + 6, z), 3, 4, 6, 18, 3, DETAIL)


def receipt_printer(s, x, y, slip=70, ink=BOLD):
    """A thermal receipt printer with a long slip curling out of its top slot. Returns the slip face."""
    s.box(x, y, 0, 70, 70, 34, 8)
    top = G(x, y + 70, 34)
    rect(s, top, 8, 40, 54, 4, 2, DETAIL)
    rect(s, F(x, y + 70, 0), 8, 10, 14, 6, 2, DETAIL)
    circle(s, F(x, y + 70, 0), 58, 13, 2.4, EDGE)
    at = lean(x + 12, y + 28, 34, -8)
    slab(s, at, [(0, 0), (46, 0), (46, slip)] + [(46 - k*46/8, slip + (3 if k % 2 else 0)) for k in range(9)], .6, ink)
    return at


def glovebox(s, x, y, w=150, d=80, h=90):
    """A sealed isolation glovebox: frame, window and two glove ports. Returns the window face and floor height."""
    s.box(x - 4, y - 4, 0, w + 8, d + 8, 8, 3)
    s.box(x, y, 8, w, 3, h, 1)
    s.box(x, y, 8, 3, d, h, 1)
    return F(x, y + d, 8)


def glovebox_front(s, x, y, w=150, d=80, h=90):
    s.box(x + w - 3, y, 8, 3, d, h, 1)
    s.box(x, y, 8 + h, w, d, 4, 1)
    f = F(x, y + d, 8)
    s.box(x, y + d - 3, 8, w, 3, 10, 1)
    s.box(x, y + d - 3, 8 + h - 6, w, 3, 6, 1)
    rect(s, f, 0, 0, w, h, 1, EDGE)
    for u in (w*.2, w*.8):
        circle(s, f, u, h*.34, 13, EDGE)
        circle(s, f, u, h*.34, 10, DETAIL)
    path(s, f, [(6, h - 6), (26, h - 26)], GUIDE)
    path(s, f, [(16, h - 6), (30, h - 20)], GUIDE)


def pencil(s, x, y, z, length=90, r=3, ink=EDGE, along="x"):
    """A pencil lying on the ground along +x (or +y), its sharpened tip at the far end."""
    if along == "x":
        s.tube([(x, y, z + r), (x + length, y, z + r)], r, ink)
        s.line([(x + length + 1, y - r*.8, z + r), (x + length + 12, y, z + r), (x + length + 1, y + r*.8, z + r)], ink)
        s.line([(x + 8, y - r, z + r), (x + 8, y + r, z + r)], DETAIL)
    else:
        s.tube([(x, y, z + r), (x, y + length, z + r)], r, ink)
        s.line([(x - r*.8, y + length + 1, z + r), (x, y + length + 12, z + r), (x + r*.8, y + length + 1, z + r)], ink)


def conveyor(s, x, y, L=170, w=50, h=30):
    """A short belt conveyor on legs; returns the belt height."""
    for lx in (x + 10, x + L - 16):
        for ly in (y + 4, y + w - 8):
            s.box(lx, ly, 0, 5, 5, h - 6, 1)
    s.box(x, y, h - 8, L, w, 8, 4)
    top = G(x, y + w, h)
    for k in range(1, 14):
        path(s, top, [(k*L/14, 4), (k*L/14, w - 4)], GUIDE)
    f = F(x, y + w, h - 8)
    for k in range(9):
        circle(s, f, 8 + k*(L - 16)/8, 4, 2.4, DETAIL)
    return h


def rolodex(s, x, y, w=90, r0=10, r1=46, n=11, flipped=None):
    """A rotary card file: cards fan around a horizontal axle along x. Returns the flipped card face."""
    ax_y, ax_z = y, 34
    s.box(x - 14, y - 34, 0, w + 28, 68, 6, 4)
    for sx in (x - 10,):
        side = R(sx, y + 22, 6)
        slab(s, side, [(0, 0), (44, 0), (36, 30), (8, 30)], 4)
    s.tube([(x - 8, ax_y, ax_z), (x + w + 8, ax_y, ax_z)], 3)
    faces = []
    angles = [40 + 100*k/(n - 1) for k in range(n)]
    order = sorted(range(n), key=lambda k: angles[k])
    flip_face = None
    for k in order[::-1]:
        a = radians(angles[k])
        if k == flipped:
            a = radians(-10)
        d = (0, cos(a), sin(a))
        at = plane((x, ax_y + d[1]*r0, ax_z + d[2]*r0), (1, 0, 0), d)
        ink = BOLD if k == flipped else EDGE
        slab(s, at, squircle(w, r1 - r0, 2), .8, ink)
        if k == flipped:
            flip_face = at
            lines(s, at, 8, 26, [50, 40, 56], 6)
            rect(s, at, w - 26, 24, 18, 6, 1.5, EDGE)
    side = R(x + w + 10, y + 22, 6)
    slab(s, side, [(0, 0), (44, 0), (36, 30), (8, 30)], 4)
    s.disk(x + w + 14, ax_y, ax_z - 4, 0.1, .1, .1) if False else None
    return flip_face


def deadbolt_door(s, inserted=False, keypad=False, pulled=False):
    """A section of door with a round deadbolt rose and keyed cylinder on its face (+y) and the bolt on its edge."""
    s.box(0, 0, 0, 90, 14, 150, 2)
    edge = R(90, 14, 0)
    rect(s, edge, 3, 46, 8, 22, 1.5, EDGE)
    circle(s, edge, 7, 57, 2.4, DETAIL)
    door = F(0, 14, 0)
    rect(s, door, 8, 8, 70, 134, 2, GUIDE)
    cx, cz = 56, 60
    rose = F(0, 18, 0)
    slab(s, rose, oval(cx, cz, 20, 20, count=64)[:-1], 4)
    for a in (90, 270):
        circle(s, rose, cx + 14*cos(radians(a)), cz + 14*sin(radians(a)), 1.4, DETAIL)
    cyl_y = 40 if pulled else 24
    if pulled:
        circle(s, rose, cx, cz, 11, EDGE)
        circle(s, rose, cx, cz, 9, GUIDE)
        for a in (0, 90, 180, 270):
            s.line([(cx + 11*cos(radians(a)), 18, cz + 11*sin(radians(a))),
                    (cx + 11*cos(radians(a)), cyl_y - 8, cz + 11*sin(radians(a)))], GUIDE, dashed=True)
    cyl = F(0, cyl_y, 0)
    slab(s, cyl, oval(cx, cz, 11, 11, count=48)[:-1], 6 if not pulled else 16, BOLD if pulled else EDGE)
    circle(s, cyl, cx, cz, 8, DETAIL)
    keyway = [(-1.8, -6), (1.8, -6), (1.8, 0), (3.2, 3), (1.6, 6), (-1.6, 6), (-3.2, 3), (-1.8, 0)]
    loop(s, cyl, [(cx + u, cz + v) for u, v in keyway], EDGE)
    if inserted:
        s.box(cx - 1.2, cyl_y, cz - 4, 2.4, 10, 8, .5)
        bow = R(cx + 1.6, cyl_y + 34, cz - 12)
        slab(s, bow, squircle(26, 24, 9), 3.2, BOLD)
        circle(s, bow, 18, 12, 3.4, EDGE)
    if keypad:
        s.box(36, 14, 92, 40, 10, 44, 4, BOLD)
        kp = F(36, 24, 92)
        for r_ in range(4):
            for c in range(3):
                rect(s, kp, 8 + c*9, 6 + r_*8, 6, 5, 1.5, EDGE)
        circle(s, kp, 20, 40, 1.6, BOLD)
    return door


def cassette(s, x, y, z, ink=EDGE):
    """A compact cassette tape lying flat: shell, window, two hubs and screw dots."""
    s.box(x, y, z, 100, 64, 9, 4, ink)
    t = G(x, y + 64, z + 9)
    rect(s, t, 8, 8, 84, 46, 3, DETAIL)
    rect(s, t, 26, 24, 48, 18, 4, EDGE)
    for u in (36, 64):
        circle(s, t, u, 33, 6, EDGE)
        for a in range(0, 360, 60):
            path(s, t, [(u + 3*cos(radians(a)), 33 + 3*sin(radians(a))), (u + 5*cos(radians(a)), 33 + 5*sin(radians(a)))], DETAIL)
    path(s, t, [(30, 8), (34, 2), (66, 2), (70, 8)], DETAIL)
    for u, v in ((5, 5), (95, 5), (5, 59), (95, 59), (50, 59)):
        circle(s, t, u, v, 1.2, DETAIL)
    return t


def binder_clip(s, x, y, z, w=34, ink=BOLD):
    """A black binder clip gripping a stack edge along x, its wire handles folded up."""
    s.solid([(x, y), (x + w, y), (x + w, y + 14), (x, y + 14)], z - 6, 10, ink=ink)
    for u in (x + 6, x + w - 6):
        s.line([(u, y + 2, z + 4), (u, y - 4, z + 20), (u + (w - 12 if u < x + w/2 else -(w - 12))*.0, y - 6, z + 26)], EDGE)
    s.line([(x + 6, y - 6, z + 26), (x + w - 6, y - 6, z + 26)], EDGE)


def eraser(s, x, y, z, ink=BOLD):
    s.box(x, y, z, 34, 16, 10, 3, ink)
    s.box(x + 12, y - .4, z - .01, 22, 16.8, 10.2, 1, ink)
    f = F(x + 12, y + 16.4, z)
    path(s, f, [(4, 5), (18, 5)], DETAIL)


def globe(s, x, y, z=0, r=40, ink=EDGE):
    """A desk globe: round foot, stem, sphere with meridians and a half-ring mount in the x-z plane."""
    s.disk(x, y, z, r*.55, r*.55, 5)
    s.tube([(x, y, z + 5), (x, y, z + 16)], 3)
    cz = z + 18 + r
    turned(s, [(.1, cz - r)] + [(r*sin(radians(a)), cz - r*cos(radians(a))) for a in range(10, 171, 10)] + [(.1, cz + r)],
           x, y, 0, ink, steps=2)
    for zz in (0, .45, -.45):
        rr = r*cos(zz*1.2)
        s.line([(x + a, y + b, cz + r*sin(zz*1.2)) for a, b in oval(0, 0, rr, rr, -45, 135, 30)], DETAIL)
    s.line([(x + r*sin(radians(a))*.0, y + r*sin(radians(a)), cz - r*cos(radians(a))) for a in range(0, 181, 6)], DETAIL)
    s.line([(x + r*sin(radians(a)), y, cz - r*cos(radians(a))) for a in range(0, 181, 6)], DETAIL)
    s.tube([(x + (r + 5)*cos(radians(a)), y, cz + (r + 5)*sin(radians(a))) for a in range(-100, 101, 8)], 1.8)
    return cz


def cloud(s, x, y, z, k=1.0, ink=EDGE):
    """A rain cloud built from overlapping turned puffs."""
    s.box(x - 36*k, y - 20*k, z, 72*k, 40*k, 8*k, 20*k, ink)
    for dx, dy, r in ((-16, -6, 16), (6, -8, 22), (24, 4, 13), (-28, 6, 12), (0, 8, 15)):
        turned(s, [(r*k, 0)] + [(r*k*cos(radians(a)), r*k*sin(radians(a))) for a in range(15, 91, 15)][:-1] + [(.1, r*k)],
               x + dx*k, y + dy*k, z + 6*k, ink, steps=2)


def paper_roll(s, x, y, z, r=9, L=30, ink=EDGE):
    """A paper roll lying with its axis along x; returns the end face centre."""
    end = R(x + L, y, z)
    slab(s, end, oval(0, r, r, r, count=48)[:-1], L, ink)
    circle(s, end, 0, r, r*.35, DETAIL)


def wrench(s, x, y, z, L=90, ink=EDGE):
    """An open-ended wrench lying flat along +x, its jaw opening toward +x."""
    g = G(x, y, z + 3)
    r = 13
    head = [(L + r*cos(radians(a)), r*sin(radians(a))) for a in range(35, 326, 10)]
    out = [(0, -4.5)] + [(L - r*.9, -5)] + head[::-1][:0] + []
    ring_lo = [(L + r*cos(radians(a)), r*sin(radians(a))) for a in range(215, 326, 10)]
    ring_hi = [(L + r*cos(radians(a)), r*sin(radians(a))) for a in range(35, 146, 10)]
    outline = ([(-4, -5), (L - 11, -6)] + ring_lo + [(L + 6, -5), (L - 2, -5), (L - 2, 5), (L + 6, 5)] + ring_hi +
               [(L - 11, 6), (-4, 5)] + [(-4 + 6*cos(radians(a)), 6*sin(radians(a))) for a in range(100, 261, 20)])
    slab(s, g, outline, 3, ink)
    circle(s, g, 0, 0, 2.6, DETAIL)
    path(s, g, [(8, 0), (L - 16, 0)], DETAIL)


def blister(s, x, y, z, cols=4, rows=2, taken=(), ink=EDGE):
    s.box(x, y, z, cols*22 + 8, rows*30 + 8, 2, 3, ink)
    for c in range(cols):
        for r in range(rows):
            cx, cy = x + 15 + c*22, y + 19 + r*30
            if (c, r) in taken:
                rect(s, G(cx - 7, cy + 11, z + 2), 0, 0, 14, 22, 6, DETAIL, dashed=True)
                continue
            s.solid(rounded(cx - 7, cy - 11, 14, 22, 6.9), z + 2, 5, rounded(cx - 5, cy - 9, 10, 18, 4.9))


def locker_bank(s, x, y, cols=3, rows=3, cw=34, ch=30, d=40, open_cell=None, panel=True, contents=None, bold_cell=None):
    """A bank of parcel lockers facing +y with a keypad column; `open_cell` (c, r) swings its door open."""
    W = cols*cw + (22 if panel else 0) + 4
    H = rows*ch + 4
    s.box(x - 2, y - 2, 0, W + 4, d + 4, 4, 2)
    s.box(x, y, 4, W, d, H, 2)
    f = F(x, y + d, 4)
    for c in range(cols):
        for r in range(rows):
            u, v = 2 + c*cw, 2 + r*ch
            ink = BOLD if (c, r) == bold_cell else DETAIL
            if (c, r) == open_cell:
                s.face([(x + u + 1, y + d - 30, 4 + v + 1), (x + u + cw - 1, y + d - 30, 4 + v + 1),
                        (x + u + cw - 1, y + d - 30, 4 + v + ch - 1), (x + u + 1, y + d - 30, 4 + v + ch - 1)], GUIDE)
                s.face([(x + u + 1, y + d - 30, 4 + v + 1), (x + u + 1, y + d, 4 + v + 1), (x + u + cw - 1, y + d, 4 + v + 1),
                        (x + u + cw - 1, y + d - 30, 4 + v + 1)], GUIDE)
                if contents:
                    contents(s, x + u + 4, y + d - 26, 4 + v + 1, cw - 8, 22)
                rect(s, f, u + 1, v + 1, cw - 2, ch - 2, 1, EDGE)
                door = plane((x + u + 1, y + d, 4 + v + 1), (0, 1, 0), (0, 0, 1))
                slab(s, door, squircle(cw - 4, ch - 2, 1), 1.6, BOLD)
                continue
            rect(s, f, u + 1, v + 1, cw - 2, ch - 2, 1, ink)
            rect(s, f, u + cw - 8, v + ch/2 - 3, 3, 6, 1, ink)
    if panel:
        u = cols*cw + 4
        rect(s, f, u, H*.55, 16, 18, 2, EDGE)
        for r_ in range(3):
            for c in range(3):
                circle(s, f, u + 3 + c*5, H*.32 + r_*5, 1.2, DETAIL)
        rect(s, f, u + 2, H*.12, 12, 4, 1.5, DETAIL)
    return f
