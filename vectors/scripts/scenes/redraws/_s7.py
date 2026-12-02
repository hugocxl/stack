"""Shared real objects for slice s7 redraws, all built on the isometric axes.

Builds on the plane and slab primitives of `_s2`. Every object is drawn back to front, so
later parts hide earlier ones, and returns the plane its printed detail belongs on.
"""
from math import cos, radians, sin

from shapely.geometry import Polygon
from shapely.ops import unary_union

from geometry import BOLD, DETAIL, EDGE, GUIDE, oval, project, rounded
from scenes.redraws._kit import _strokes
from scenes.redraws._s2 import (Plane, circle, front, ground, leaning, line, loop, plate, rod_x,
                                rows, rrect, side, slab)


def glyph_on(s, plane, kind, u, v, size, ink=BOLD):
    """A kit glyph printed on any plane."""
    for stroke in _strokes(kind, size):
        line(s, plane, [(u + a, v + b) for a, b in stroke], ink)


def rod_y(s, y0, y1, x, z, r, ink=EDGE):
    """A round bar along y with its visible +y end cap."""
    ring = lambda y: [(x + r*cos(radians(a)), y, z + r*sin(radians(a))) for a in range(0, 360, 10)]
    a, b = [project(p) for p in ring(y0)], [project(p) for p in ring(y1)]
    hull = unary_union([Polygon(a).buffer(0), Polygon(b).buffer(0), Polygon(a + b).convex_hull])
    s.layers.append((hull.boundary, hull, ink))
    s.face(ring(max(y0, y1)), ink)


def link(s, plane, u, v, w, h, r=1.6, ink=EDGE, part=None):
    """A chain link: a rounded loop of round bar on `plane`, optionally only its near or far half."""
    loop_points = rounded(u - w/2, v - h/2, w, h, h/2 - .01)
    pts = [plane.at(a, b) for a, b in loop_points]
    if part is not None:
        mid = v
        keep = [p for p, (a, b) in zip(pts, loop_points) if (b >= mid) == (part == "top")]
        pts = keep
        s.tube(pts, r, ink)
        return
    s.tube(pts + pts[:1], r, ink)


def chain_pair(s, x, y, z, size=14, ink=BOLD):
    """Two interlocked links: one upright facing +y, the other upright facing +x."""
    a = front(x, y, z)
    b = side(x + size*.55, y, z)
    link(s, b, 0, 0, size*1.5, size*.75, ink=EDGE, part="bottom")
    link(s, a, 0, 0, size*1.5, size*.75, ink=ink)
    link(s, b, 0, 0, size*1.5, size*.75, ink=EDGE, part="top")


def rack(s, x=0, y=0, units=4, out=None, w=52, d=46, uh=13, ink_out=BOLD, plaque=None):
    """A server rack cabinet with stacked units; unit `out` slides forward along +y."""
    h = units*uh + 14
    s.box(x, y, 0, w, d, 4, 2, DETAIL)
    s.box(x, y, 4, w, d, h, 2)
    face = front(x, y + d, 4)
    rrect(s, face, 3, 4, w - 6, h - 8, 1.5, DETAIL)
    for i in range(units):
        v = 7 + i*uh
        if i == out:
            continue
        rrect(s, face, 5, v, w - 10, uh - 2.5, 1, EDGE)
        for k in range(5):
            line(s, face, [(9 + k*3, v + 3), (9 + k*3, v + uh - 5.5)], DETAIL)
        circle(s, face, w - 12, v + (uh - 2.5)/2, 1.3, BOLD if i == 0 else DETAIL)
        line(s, face, [(w - 24, v + (uh - 2.5)/2), (w - 17, v + (uh - 2.5)/2)], DETAIL)
    side_face = side(x + w, y + d, 4)
    for k in range(4):
        line(s, side_face, [(8, h - 10 - k*3), (d - 8, h - 10 - k*3)], DETAIL)
    if plaque:
        plate(s, front(x + w/2 - 10, y + d, 4 + h - 6), 0, -2, 20, 2, .5, .5, DETAIL)
    if out is not None:
        v = 4 + 7 + out*uh
        s.box(x + 5, y + d - 20, v, w - 10, 44, uh - 2.5, 1, ink_out)
        f = front(x + 5, y + d + 24, v)
        for k in range(5):
            line(s, f, [(4 + k*3, 3), (4 + k*3, uh - 5.5)], DETAIL)
        circle(s, f, w - 17, (uh - 2.5)/2, 1.3, BOLD)
        top = ground(x + 5, y + d + 24, v + uh - 2.5)
        for k in range(3):
            rrect(s, top, 4 + k*13, 6, 10, 14, 1, DETAIL)
    return h + 4


def card_file(s, cards=7, raised=None, w=70, d=62, wall=22, card_h=40, raised_by=16, ink=BOLD):
    """An index-card file box with upright tabbed cards; returns the raised card's front plane."""
    s.box(0, 0, 0, w, d, 4, 2)
    s.box(0, 0, 4, w, 3, wall, 1)
    s.box(0, 0, 4, 3, d, wall, 1, DETAIL)
    picked = None
    for i in range(cards):
        y = 8 + i*(d - 16)/(cards - 1)
        lift = raised_by if i == raised else 0
        tab = 6 + (i % 3)*20
        outline = [(0, 0), (w - 10, 0), (w - 10, card_h), (tab + 18, card_h), (tab + 16, card_h + 5),
                   (tab + 2, card_h + 5), (tab, card_h), (0, card_h)]
        p = front(5, y, 5 + lift)
        slab(s, p, outline, .9, ink if i == raised else EDGE)
        if i == raised:
            picked = p
    s.box(w - 3, 0, 4, 3, d, wall, 1)
    s.box(0, d - 3, 4, w, 3, wall, 1)
    f = front(0, d, 4)
    rrect(s, f, w/2 - 10, wall*.45, 20, 6, 3, EDGE)
    return picked


def binder(s, w=60, d=80, tabs=3, bold_tab=None):
    """An open ring binder lying flat; returns the right-hand top sheet plane (u across, v away)."""
    s.box(-w - 4, 0, 0, w, d, 2.5, 3)
    s.box(4, 0, 0, w, d, 2.5, 3)
    s.box(-4, 0, 0, 8, d, 2, 1, DETAIL)
    # Sheets and tab dividers on the right.
    for i in range(tabs):
        y = 10 + i*(d - 24)/max(tabs - 1, 1)
        s.box(w + 2, y, 2.5 + i*.6, 6, 10, .8, 1.5, BOLD if i == bold_tab else DETAIL)
    s.box(6, 2, 2.5, w - 4, d - 4, 3, 1.5, EDGE)
    sheet_plane = ground(6, d - 2, 5.5)
    # Rings: half loops over the spine, each in an x-z plane.
    for y in (14, d/2, d - 14):
        ring = [(9*cos(radians(a)) + 0, y, 4 + 7*sin(radians(a))) for a in range(0, 181, 12)]
        s.tube(ring, 1.1, EDGE)
    for y in (14, d/2, d - 14):
        circle(s, sheet_plane, 4, d - 2 - y, 1.6, DETAIL)
    return sheet_plane


def in_tray(s, w=78, d=96, sheets=4):
    """A desk letter tray with a stack of sheets; returns the top sheet's plane (u across, v away)."""
    s.box(0, 0, 0, w, d, 3, 3)
    s.box(0, 0, 3, w, 4, 14, 1)
    s.box(0, 0, 3, 4, d, 14, 1, DETAIL)
    for i in range(sheets):
        s.box(8, 8, 3 + i*1.6, w - 16, d - 16, 1.6, 1, DETAIL if i < sheets - 1 else EDGE)
    top = ground(8, d - 8, 3 + sheets*1.6)
    return top


def tray_front(s, w=78, d=96):
    """The near walls of `in_tray`, drawn after the sheet artwork so they hide its lower edge."""
    s.box(w - 4, 0, 3, 4, d, 14, 1)
    s.box(0, d - 4, 3, w, 4, 7, 1)
    s.face([(w/2 - 12, d, 10), (w/2 + 12, d, 10), (w/2 + 8, d, 6), (w/2 - 8, d, 6)], DETAIL)


def clipboard(s, w=78, d=104):
    """A clipboard lying flat, its clip at the far edge; returns the sheet plane (u across, v away)."""
    s.box(0, 0, 0, w, d, 2.5, 5)
    s.box(5, 6, 2.5, w - 10, d - 16, 1, 1.5, EDGE)
    sheet = ground(5, d - 10, 3.5)
    s.box(w/2 - 16, 2, 2.5, 32, 10, 5, 2)
    s.box(w/2 - 10, 5, 7.5, 20, 6, 2.5, 1.5, DETAIL)
    rod_x(s, w/2 - 14, w/2 + 14, 12.5, 4.5, 1.2, DETAIL)
    return sheet


def monitor(s, w=112, h=72, x=0, y=0):
    """A desktop monitor on a stand; returns its screen plane (inside the bezel)."""
    s.box(x + w/2 - 20, y - 10, 0, 40, 26, 3, 4)
    s.box(x + w/2 - 5, y - 6, 3, 10, 5, 20, 1.5)
    plate(s, front(x, y + 4, 18), 0, 0, w, h, 6, 4)
    screen = front(x, y + 4, 18)
    rrect(s, screen, 4, 6, w - 8, h - 10, 2, EDGE)
    circle(s, screen, w/2, 3, .9, DETAIL)
    return Plane(screen.at(4, 6), (1, 0, 0), (0, 0, 1), (0, 1, 0))


def lightbox(s, w=108, d=84, h=9):
    """A flat lightbox with a glowing frosted top; returns the top plane (u across, v away)."""
    s.box(0, 0, 0, w, d, h, 4)
    top = ground(0, d, h)
    rrect(s, top, 5, 5, w - 10, d - 10, 2, DETAIL)
    f = front(0, d, 0)
    circle(s, f, w - 8, h/2, 1.4, BOLD)
    line(s, f, [(8, h/2), (20, h/2)], DETAIL)
    return top


def ridge(s, y, profile, x0=0, x1=110, depth=5, ink=EDGE, top_ink=BOLD, base=0, dashed=False):
    """An upright plate on the x-z plane whose top edge follows `profile(u)`."""
    pts = [(u, profile(u)) for u in range(int(x0), int(x1) + 1, 3)]
    plane = front(0, y, base)
    slab(s, plane, pts + [(x1, 0), (x0, 0)], depth, ink)
    line(s, plane, pts, top_ink, dashed)
    return plane


def desk_mat(s, w, d, x=0, y=0):
    s.box(x, y, 0, w, d, 2, 5, DETAIL)
    return ground(x, y + d, 2)


def drawer_cabinet(s, w=64, d=56, drawers=3, dh=22, out=None, pull=30, ink=BOLD, contents=None):
    """A cabinet of drawers; drawer `out` is pulled forward by `pull`. Returns (front plane, drawer top z)."""
    h = drawers*dh + 6
    s.box(0, 0, 0, w, d, h, 3)
    f = front(0, d, 0)
    for i in range(drawers):
        v = 3 + i*dh
        if i == out:
            rrect(s, f, 3, v, w - 6, dh - 2, 1.5, DETAIL)
            continue
        rrect(s, f, 3, v, w - 6, dh - 2, 1.5, EDGE)
        s.box(w/2 - 8, d, v + dh/2 - 2, 16, 3, 3, 1.5)
    if out is not None:
        v = 3 + out*dh
        # The pulled drawer: an open box whose front sits `pull` ahead of the cabinet.
        s.box(4, d - 10, v + 1, w - 8, pull + 10, 2, 1, DETAIL)
        s.box(4, d - 10, v + 1, 3, pull + 10, dh - 4, 1, DETAIL)
        if contents:
            contents(v + 3, d - 10, d + pull - 3)
        s.box(w - 7, d - 10, v + 1, 3, pull + 10, dh - 4, 1)
        df = front(3, d + pull, v)
        plate(s, df, 0, 0, w - 6, dh - 2, 3, 1.5, ink)
        s.box(w/2 - 8, d + pull, v + dh/2 - 2, 16, 3, 3, 1.5)
        return f, (v + 1, d - 10, d + pull - 3)
    return f, None


def magnifier_flat(s, plane, u, v, r, handle=(1, -1), length=None, ink=BOLD):
    """A magnifier lying on a plane: a lens ring with thickness and a handle."""
    length = length or r*1.6
    ring = oval(u, v, r, r, count=48)[:-1]
    hole = oval(u, v, r - 2.4, r - 2.4, count=48)[:-1]
    top = plane.lift(2.2)
    s.face([plane.at(a, b) for a, b in ring], EDGE)
    s.face([top.at(a, b) for a, b in ring], ink, openings=([top.at(a, b) for a, b in hole],))
    k = (handle[0]**2 + handle[1]**2) ** .5
    hx, hy = handle[0]/k, handle[1]/k
    s.tube([top.at(u + hx*r, v + hy*r, -1), top.at(u + hx*(r + length), v + hy*(r + length), -1)], 2.2)


def terminal(s, x=0, y=0, card=True, keys_ink=DETAIL):
    """A countertop payment terminal: keypad base, sloped screen, card in the front slot."""
    w, d = 46, 64
    s.box(x, y, 0, w, d, 8, 5)
    top = ground(x, y + d, 8)
    for i in range(3):
        for j in range(4):
            s.box(x + 7 + i*12, y + d - 12 - j*9, 8, 8, 6, 2, 1.2, keys_ink)
    a = radians(32)
    screen = Plane((x + 2, y + 18, 8), (1, 0, 0), (0, -cos(a), sin(a)), (0, sin(a), cos(a)))
    plate(s, screen, 0, 0, w - 4, 24, 5, 3)
    rrect(s, screen, 4, 4, w - 12, 16, 1.5, DETAIL)
    if card:
        s.box(x + 6, y + d - 6, 2.5, w - 12, 24, 1.2, 2, BOLD)
        g = ground(x + 6, y + d + 18, 3.7)
        rrect(s, g, 4, 10, 8, 6, 1, DETAIL)
    return screen


def ticket_dispenser(s, ticket=True, ink=BOLD):
    """A wall-style ticket dispenser box with a perforated ticket hanging from its slot.

    Returns the ticket's plane (u across, v down the ticket) and its stub line v."""
    s.box(0, 0, 0, 56, 30, 70, 6)
    f = front(0, 30, 0)
    rrect(s, f, 8, 40, 40, 22, 3, DETAIL)
    circle(s, f, 28, 51, 6, DETAIL)
    rrect(s, f, 12, 30, 32, 3, 1.5, EDGE)
    circle(s, f, 28, 12, 4, EDGE)
    if ticket:
        t = Plane((14, 31, 31), (1, 0, 0), (0, 0, -1), (0, 1, 0))
        plate(s, t, 0, 0, 28, 30, .8, 1, ink)
        line(s, t, [(1, 18), (27, 18)], DETAIL, dashed=True)
        return t
    return f


def bridge_pier(s, x, y, w, d, h):
    s.box(x, y, 0, w, d, 4, 1.5, DETAIL)
    s.box(x + 2, y + 2, 4, w - 4, d - 4, h - 4, 1.5)


__all__ = ["binder", "bridge_pier", "card_file", "chain_pair", "clipboard", "desk_mat", "drawer_cabinet",
           "glyph_on", "in_tray", "lightbox", "link", "magnifier_flat", "monitor", "rack", "ridge", "rod_y",
           "terminal", "ticket_dispenser", "tray_front"]


def phone_dock(s, w=44, h=86, lean=12):
    """A smartphone leaning in a desk dock; returns its screen plane (inside the bezel)."""
    s.box(-8, -4, 0, w + 16, 40, 8, 6)
    s.box(-2, 22, 8, w + 4, 6, 6, 2, DETAIL)
    a = radians(lean)
    p = Plane((0, 26, 8), (1, 0, 0), (0, -sin(a), cos(a)), (0, cos(a), sin(a)))
    plate(s, p, 0, 0, w, h, 5, 7)
    rrect(s, p, 3, 5, w - 6, h - 10, 3, EDGE)
    rrect(s, p, w/2 - 6, h - 4, 12, 2, 1, DETAIL)
    screen = Plane(p.at(3, 5, .02), p.u, p.v, p.n)
    return screen


def tablet_stand(s, w=110, h=76, lean=18):
    """A tablet on a folding stand; returns its screen plane (inside the bezel)."""
    s.box(10, -10, 0, w - 20, 30, 4, 4, DETAIL)
    a = radians(lean)
    back = Plane((w/2 - 12, 6, 4), (1, 0, 0), (0, -sin(radians(55)), cos(radians(55))), (0, 1, 0))
    s.face([back.at(0, 0), back.at(24, 0), back.at(24, 40), back.at(0, 40)], DETAIL)
    p = Plane((0, 16, 4), (1, 0, 0), (0, -sin(a), cos(a)), (0, cos(a), sin(a)))
    plate(s, p, 0, 0, w, h, 5, 6)
    rrect(s, p, 5, 5, w - 10, h - 10, 2.5, EDGE)
    s.box(4, 14, 4, w - 8, 6, 4, 1.5)
    return Plane(p.at(5, 5, .02), p.u, p.v, p.n)


def carton(s, x, y, z, w=56, d=44, h=38, ink=EDGE, tape=True):
    """A taped shipping carton; returns its +y front plane."""
    s.box(x, y, z, w, d, h, 1.5, ink)
    if tape:
        s.box(x + w/2 - 5, y, z + h, 10, d, .4, .3, DETAIL)
        s.line([(x + w/2 - 5, y + d, z + h), (x + w/2 - 5, y + d, z + h - 8)], DETAIL)
        s.line([(x + w/2 + 5, y + d, z + h), (x + w/2 + 5, y + d, z + h - 8)], DETAIL)
    return front(x, y + d, z)


def roller_conveyor(s, x0, x1, y, d, z=14, rollers=9):
    """A roller conveyor along x on legs; returns the bed height."""
    for x in (x0 + 4, x1 - 8):
        for yy in (y + 2, y + d - 6):
            s.box(x, yy, 0, 4, 4, z, 1, DETAIL)
    s.box(x0, y, z, x1 - x0, 3, 5, 1)
    for k in range(rollers):
        xx = x0 + 6 + k*(x1 - x0 - 12)/(rollers - 1)
        s.tube([(xx, y + 3, z + 4), (xx, y + d - 3, z + 4)], 2.2, DETAIL)
    s.box(x0, y + d - 3, z, x1 - x0, 3, 5, 1)
    return z + 6
