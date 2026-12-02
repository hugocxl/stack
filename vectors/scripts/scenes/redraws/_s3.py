"""Helpers for the s3 redraws (exercise-swap to how-it-works): face mappings and real objects.

Every helper builds on the isometric axes: a face mapping is one of the three axis planes,
so drawings stay true isometric. Visible faces are +y (lower left), +x (lower right) and +z.
"""
from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE, GUIDE, oval, rounded
from scenes.redraws._sf import arc, capsule, plate, smooth, squircle, turned


# ---- face mappings: (u, v) on a plane -> scene point ---------------------------------------
def fy(x, y, z):
    """The +y face through (x, y, z): u runs along +x, v up."""
    return lambda u, v: (x + u, y, z + v)


def fx(x, y, z):
    """The +x face through (x, y, z): u runs along -y (to the right on screen), v up."""
    return lambda u, v: (x, y - u, z + v)


def fz(x, y, z):
    """The top face at height z: u along +x, v along +y."""
    return lambda u, v: (x + u, y + v, z)


def tilt(x, y, z, angle):
    """A plane through (x, y, z) leaning back about the x axis: u along +x, v up and away (-y)."""
    c, q = cos(radians(angle)), sin(radians(angle))
    return lambda u, v: (x + u, y - v*c, z + v*q)


def tilt_x(x, y, z, angle):
    """A plane through (x, y, z) leaning back about the y axis: u along -y, v up and away (-x)."""
    c, q = cos(radians(angle)), sin(radians(angle))
    return lambda u, v: (x - v*c, y - u, z + v*q)


def coins(s, x, y, z, r, count, h=2.6, ink=EDGE, top=EDGE):
    """A stack of coins: a cylinder with a groove per coin on its visible side."""
    s.disk(x, y, z, r, r, count*h, ink=ink)
    for k in range(1, count):
        s.line([(x + a, y + b, z + k*h) for a, b in oval(0, 0, r, r, -45, 135, 30)], DETAIL)
    s.line([(x + a, y + b, z + count*h) for a, b in oval(0, 0, r*.72, r*.72, count=40)], DETAIL)


def loop(s, at, pts, ink=DETAIL, closed=True):
    pts = list(pts)
    s.line([at(u, v) for u, v in pts + (pts[:1] if closed else [])], ink)


def rrect(s, at, u, v, w, h, r=1.5, ink=DETAIL):
    loop(s, at, [(u + a, v + b) for a, b in rounded(0, 0, w, h, r)], ink)


def circle(s, at, u, v, r, ink=DETAIL, a0=0, a1=360):
    s.line([at(u + a, v + b) for a, b in oval(0, 0, r, r, a0, a1, 48)], ink)


def seg(s, at, a, b, ink=DETAIL):
    s.line([at(*a), at(*b)], ink)


def panel(s, at, w, h, depth, r=2, ink=EDGE, back=(0, -1, 0)):
    """An upright or flat plate of w x h on face `at`, thickness behind it."""
    return plate(s, at, squircle(w, h, r), depth, back, ink)


# ---- objects -------------------------------------------------------------------------------
def cabinet(s, x, y, z, w, d, h, rows, pulled=None, out=18, r=1.5):
    """A drawer cabinet; its drawer fronts face +y. `pulled` is the index (0 = bottom) of an open drawer."""
    s.box(x, y, z, w, d, h, r)
    gap, base, top = 2.2, 3, 3
    rh = (h - base - top - gap*(rows - 1))/rows
    face = fy(x, y + d, z)
    for i in range(rows):
        v = base + i*(rh + gap)
        if i == pulled:
            continue
        rrect(s, face, 3, v, w - 6, rh, 1.2, DETAIL)
        s.line([face(w/2 - 6, v + rh*.62), face(w/2 + 6, v + rh*.62)], DETAIL)
    if pulled is not None:
        v = base + pulled*(rh + gap)
        s.box(x + 4, y + d - 4, z + v + 1.5, w - 8, out + 4, rh - 3, 1)
        s.box(x + 3, y + d + out, z + v, w - 6, 2.4, rh, 1)
        f = fy(x + 3, y + d + out + 2.4, z + v)
        s.line([f(w/2 - 9, rh*.6), f(w/2 + 3, rh*.6)], BOLD)
    return face


def keys(s, at, cols, rows, u0, v0, kw, kh, gap, ink=DETAIL, skip=()):
    for i in range(cols):
        for j in range(rows):
            if (i, j) in skip:
                continue
            rrect(s, at, u0 + i*(kw + gap), v0 + j*(kh + gap), kw, kh, min(kw, kh)*.3, ink)


def keycap(s, x, y, z, w, d, h=2.2, ink=EDGE):
    s.solid(rounded(x, y, w, d, min(w, d)*.25), z, h, top=rounded(x + .6, y + .6, w - 1.2, d - 1.2, min(w, d)*.2),
            ink=ink, crease=False)


def post(s, x, y, z, h, r=1.6, ink=EDGE):
    s.solid(oval(x, y, r, r, count=24)[:-1], z, h, ink=ink, crease=False)


def wheel(s, x, y, z, r, depth=4, hub=.4):
    """A wheel standing in the x-z plane, its face toward +y."""
    from scenes.redraws._kit import coin
    coin(s, x, y, z, r, depth=depth)
    s.line([(x + a, y + .02, z + b) for a, b in oval(0, 0, r*hub, r*hub, count=36)], DETAIL)


def wheel_x(s, x, y, z, r, depth=4, hub=.4):
    """A wheel standing in the y-z plane, its face toward +x."""
    from shapely.geometry import MultiPoint
    from geometry import knockout_layer, project
    ring = lambda xx, rr: [(xx, y + rr*cos(radians(a)), z + rr*sin(radians(a))) for a in range(0, 360, 8)]
    front, back = ring(x, r), ring(x - depth, r)
    hull = MultiPoint([project(p) for p in front + back]).convex_hull
    s.layers.append((hull.boundary, hull, EDGE))
    s.line(front + front[:1], EDGE)
    hub_ring = ring(x + .02, r*hub)
    s.line(hub_ring + hub_ring[:1], DETAIL)


def leaf_sheet(s, at, w, h, lines=4, ink=EDGE, margin=4, fill=.8):
    """A thin sheet (no thickness) with ruled lines."""
    s.face([at(u, v) for u, v in squircle(w, h, 1)], ink)
    for i in range(lines):
        v = h - margin - 2 - i*((h - 2*margin)/max(lines, 1))
        s.line([at(margin, v), at(margin + (w - 2*margin)*(fill if i % 3 != 2 else fill*.6), v)], DETAIL)


def tray(s, x, y, z, w, d, h, wall=2, r=2):
    """An open tray: walls with a visible inner rim."""
    s.box(x, y, z, w, d, h, r)
    inner = [(x + wall + a, y + wall + b, z + h) for a, b in rounded(0, 0, w - 2*wall, d - 2*wall, max(r - 1, .5))]
    s.line(inner + inner[:1], DETAIL)
    # The inner far walls drop down to the floor of the tray.
    s.line([(x + wall, y + d - wall, z + h), (x + wall, y + d - wall, z + 1.5)], GUIDE)
    s.line([(x + w - wall, y + wall, z + h), (x + w - wall, y + wall, z + 1.5)], GUIDE)
    s.line([(x + wall, y + d - wall, z + 1.5), (x + wall, y + wall, z + 1.5), (x + w - wall, y + wall, z + 1.5)], GUIDE)


def lamp_bar(s, at, u, v, w):
    s.line([at(u, v), at(u + w, v)], BOLD)


__all__ = ["BOLD", "DETAIL", "EDGE", "GUIDE", "arc", "cabinet", "capsule", "circle", "coins", "tilt", "tilt_x", "fx", "fy", "fz", "keycap",
           "keys", "leaf_sheet", "loop", "oval", "panel", "plate", "post", "rounded", "rrect", "seg", "smooth",
           "squircle", "tray", "turned", "wheel", "wheel_x"]


def letter_trays(s, x=0, y=0, z=0, w=64, d=84, tiers=2, gap=22, sheets=3):
    """Stacked desk letter trays open toward +y, the top one holding a few sheets."""
    for k in range(tiers):
        zz = z + k*gap
        s.box(x, y, zz, w, d, 2.5, 1.5)
        s.box(x, y, zz + 2.5, 3, d, 8, .8)
        s.box(x + w - 3, y, zz + 2.5, 3, d, 8, .8)
        s.box(x, y, zz + 2.5, w, 3, 12, .8)
        if k < tiers - 1:
            for px, py in ((x + 2, y + d - 6), (x + w - 5, y + d - 6)):
                s.box(px, py, zz + 10.5, 3, 3, gap - 10.5, .5)
    top = z + (tiers - 1)*gap + 2.5
    for k in range(sheets):
        s.box(x + 5, y + 4 + k*.6, top + k*1.1, w - 10, d - 12, .6, .6)
    sheet = fz(x + 5, y + 4, top + sheets*1.1)
    for i, v in enumerate(range(10, d - 22, 7)):
        seg(s, sheet, (6, v), (w - 18 - (i % 3)*6, v), DETAIL)
    return x + w, y + d, top


def laptop(s, x=0, y=0, z=0, w=104, d=70, lean=76, screen_h=66):
    """An open laptop: a keyboard deck with keys and trackpad, and a lid leaning back on its hinge.

    Returns the screen mapping (u right, v up) inset inside the bezel."""
    lid = tilt(x, y + 2, z + 5, lean)
    plate(s, lid, squircle(w, screen_h, 4), 3, (0, -1, 0))
    rrect(s, lid, 4, 4, w - 8, screen_h - 9, 1.5, DETAIL)
    s.box(x, y, z, w, d, 5, 4)
    deck = fz(x, y, z + 5)
    rrect(s, deck, 7, 6, w - 14, 34, 1.5, GUIDE)
    cols = 13
    kw = (w - 18 - (cols - 1)*1.4)/cols
    for j in range(4):
        for i in range(cols):
            rrect(s, deck, 9 + i*(kw + 1.4), 8 + j*7.6, kw, 6.2, .9, DETAIL)
    rrect(s, deck, 9 + 3*(kw + 1.4), 8 + 4*7.6 - 1.4, 6*(kw + 1.4) - 1.4, 4.4, .9, DETAIL)
    rrect(s, deck, w/2 - 17, 47, 34, 18, 2, DETAIL)
    return lambda u, v: lid(4 + u, 4 + v)


def hourglass(s, x, y, z, h=40, r=11):
    s.box(x - r - 2, y - r - 2, z, 2*r + 4, 2*r + 4, 3, 1.5)
    turned(s, [(r - 1, 0), (r, 4), (r*.7, h*.3), (2, h/2), (r*.7, h*.7), (r, h - 4), (r - 1, h)], x, y, z + 3)
    s.box(x - r - 2, y - r - 2, z + h + 3, 2*r + 4, 2*r + 4, 3, 1.5)
    for a, b in ((-r - .5, -r - .5), (r - 1.5, r - 1.5), (r - 1.5, -r - .5), (-r - .5, r - 1.5)):
        post(s, x + a + 1, y + b + 1, z + 3, h, 1.2)


def drum_x(s, x0, x1, y, z, r, ink=EDGE):
    """A cylinder lying along x, its round end facing +x. Returns the end-face mapping."""
    from shapely.geometry import MultiPoint
    from geometry import project
    ring = lambda x: [(x, y + r*cos(radians(a)), z + r*sin(radians(a))) for a in range(0, 360, 5)]
    hull = MultiPoint([project(p) for p in ring(x0) + ring(x1)]).convex_hull
    s.layers.append((hull.boundary, hull, ink))
    end = ring(x1)
    s.line(end + end[:1], ink)
    return lambda u, v: (x1 + .02, y - u, z + v)


def drum_y(s, y0, y1, x, z, r, ink=EDGE):
    """A cylinder lying along y, its round end facing +y. Returns the end-face mapping."""
    from shapely.geometry import MultiPoint
    from geometry import project
    ring = lambda y: [(x + r*cos(radians(a)), y, z + r*sin(radians(a))) for a in range(0, 360, 5)]
    hull = MultiPoint([project(p) for p in ring(y0) + ring(y1)]).convex_hull
    s.layers.append((hull.boundary, hull, ink))
    end = ring(y1)
    s.line(end + end[:1], ink)
    return lambda u, v: (x + u, y1 + .02, z + v)


def file_folder(s, x=0, y=0, z=0, w=86, h=62, sheets=3, ink=EDGE, label=DETAIL, gap=2.2):
    """A tabbed manila folder standing on its spine, papers inside and the front cover leaning
    forward. Returns the mapping of the front cover (u right, v up)."""
    from scenes.redraws._sf import left_face
    back = left_face(x, y, z)
    plate(s, back, [(0, 0), (w, 0), (w, h), (w*.62, h), (w*.58, h + 8), (w*.3, h + 8), (w*.26, h), (0, h)], 1.2, (0, -1, 0))
    seg(s, back, (w*.33, h + 4), (w*.52, h + 4), label)
    for k in range(sheets):
        at = left_face(x + 3 + k*.8, y + 1.2 + (k + 1)*gap*.6, z + 1)
        s.face([at(u, v) for u, v in [(0, 0), (w - 8, 0), (w - 8, h - 6 - k*2.5), (0, h - 6 - k*2.5)]], EDGE)
        for i, v in enumerate(range(int(h - 14 - k*2.5), 6, -6)):
            seg(s, at, (6, v), (w - 18 - (i % 3)*8, v))
    front = tilt(x, y + 1.2 + (sheets + 1)*gap*.6 + 1, z, 100)
    plate(s, front, squircle(w, h - 14, 1.5), 1.2, (0, -1, 0), ink)
    rrect(s, front, w - 30, h - 30, 22, 8, 1, DETAIL)
    return front


def funnel_stand(s, fill=None, sieve=False, x=46, y=26):
    """A filter funnel held by a ring clamp on a lab stand, over a graduated beaker.

    Returns the centre of the funnel mouth (x, y, z)."""
    s.box(0, 0, 0, 84, 56, 5, 2)
    post(s, 10, y, 5, 118, 2.4)
    # The beaker under the outlet.
    turned(s, [(15, 0), (15, 42), (16.5, 43.5)], x, y, 5)
    for k in range(1, 7):
        z = 5 + k*5.5
        s.line([(x + 15*cos(radians(a)), y + 15*sin(radians(a)), z) for a in range(25, 66 if k % 2 else 76, 4)], DETAIL)
    if fill:
        s.line([(x + 14.9*cos(radians(a)), y + 14.9*sin(radians(a)), 5 + fill) for a in range(-45, 136, 5)], BOLD)
    # Clamp arm from the rod to the ring.
    s.box(10, y - 2, 86, x - 18, 4, 4, .8)
    turned(s, [(2.4, 0), (2.4, 24), (4, 26), (24, 46), (25.5, 48)], x, y, 62)
    s.line([(x + a, y + b, 110) for a, b in oval(0, 0, 22, 22, count=72)], DETAIL)
    if sieve:
        for k in range(-3, 4):
            c = k*6
            h = (22**2 - c**2)**.5
            s.line([(x + c, y - h, 110), (x + c, y + h, 110)], DETAIL)
            s.line([(x - h, y + c, 110), (x + h, y + c, 110)], DETAIL)
    s.line([(x + a, y + b, 88) for a, b in oval(0, 0, 13, 13, -50, 140, 40)], EDGE)
    s.line([(x + a, y + b, 86) for a, b in oval(0, 0, 13, 13, -50, 140, 40)], EDGE)
    return x, y, 110


def token(s, kind, x, y, z, ink=BOLD):
    """A small object dropped into a filter: calendar, folder, pin or key."""
    from scenes.redraws._sf import left_face
    if kind == "calendar":
        s.box(x - 9, y - 3, z, 18, 6, 16, 1.5, ink=ink)
        f = left_face(x - 9, y + 3, z)
        seg(s, f, (2, 11), (16, 11), ink)
        for i in range(4):
            for j in range(2):
                rrect(s, f, 2.5 + i*3.6, 3 + j*3.6, 2.2, 2.2, .4, DETAIL)
        for u in (5, 13):
            s.line([f(u, 14), f(u, 19)], ink)
    elif kind == "folder":
        f = left_face(x - 10, y, z)
        plate(s, f, [(0, 0), (20, 0), (20, 13), (10, 13), (8.5, 15.5), (1.5, 15.5), (0, 13)], 2, (0, -1, 0), ink)
        seg(s, f, (3, 9), (17, 9))
    elif kind == "pin":
        s.line([(x, y, z), (x, y, z + 10)], ink)
        turned(s, [(.1, -5), (5, 0), (.1, 5)], x, y, z + 15, ink=ink, steps=3)
    elif kind == "key":
        f = left_face(x - 10, y, z)
        plate(s, f, [(a + 6, b + 8) for a, b in oval(0, 0, 6, 6, count=30)[:-1]], 1.6, (0, -1, 0), ink)
        circle(s, f, 6, 8, 2, DETAIL)
        plate(s, f, [(11, 6.6), (26, 6.6), (26, 3), (23, 3), (23, 5), (20, 5), (20, 3), (17, 3), (17, 6.6)][::-1] + [], 1.6, (0, -1, 0), ink)


def service_bell(s, x, y, z, ink=EDGE):
    turned(s, [(9, 0), (9, 1.6), (8, 2.4)], x, y, z, ink=ink, steps=2)
    turned(s, [(7.4, 0), (7, 3), (5, 6.5), (2, 8), (.1, 8.4)], x, y, z + 2.4, ink=ink)
    s.disk(x, y, z + 10.6, .9, .9, 2.2, ink=ink)
    s.disk(x, y, z + 12.8, 2.2, 2.2, 1, ink=ink)


def key_card(s, x, y, z, w=34, d=22, ink=EDGE):
    s.box(x, y, z, w, d, 1, 2.5, ink=ink)
    top = fz(x, y, z + 1)
    rrect(s, top, 3, 3, 9, 7, 1, DETAIL)
    s.line([top(3, d - 5), top(w - 3, d - 5)], DETAIL)
    s.line([top(16, 6), top(w - 4, 6)], DETAIL)


def drop_box(s, sheet=True, flap=False, lifted=0, line_ink=DETAIL):
    """A steel form drop box on a pedestal; a form stands half inserted in its top slot.

    Returns the front face mapping of the body (u right, v up from its base)."""
    from scenes.redraws._sf import left_face
    W, D = 56, 40
    s.box(6, 6, 0, W - 12, D - 12, 4, 1.5)
    s.box(W/2 - 6, D/2 - 6, 4, 12, 12, 34, 1)
    s.box(0, 0, 38, W, D, 34, 3)
    s.face([(0, D, 72), (W, D, 72), (W, D - 8, 78), (0, D - 8, 78)], EDGE)
    s.box(0, 0, 72, W, D - 8, 6, 1)
    s.box(7, D/2 - 2, 78, W - 14, 4, .4, .4, ink=DETAIL)
    if sheet:
        at = left_face(10, D/2, 78.4)
        top = 34 + lifted
        s.face([at(u, v) for u, v in [(0, 0), (36, 0), (36, top), (0, top)]], EDGE)
        for i, v in enumerate(range(int(top) - 6, 3, -5)):
            seg(s, at, (5, v), (28 if i % 2 else 31, v), line_ink if i == 2 else DETAIL)
    front = fy(0, D, 38)
    rrect(s, front, 6, 6, W - 12, 22, 2, DETAIL)
    rrect(s, front, W/2 - 4, 18, 8, 6, 1, EDGE)
    if flap:
        s.box(4, D/2 - 4, 78, W - 8, 8, 2, 1, ink=BOLD)
    return front
