"""Isometric building blocks for the s0 redraws (a-b-sample-size-planning to build-matrix).

Every helper works on the three isometric planes only: `xz` faces the viewer's lower left
(+y), `yz` faces the lower right (+x) and `xy` is the ground or a top face. Thickness always
runs along a plate's own normal, and rods that pass over and under each other are drawn
with true occlusion.
"""
from math import cos, radians, sin

from shapely.geometry import LineString, MultiPoint, Point, Polygon
from shapely.ops import unary_union

from geometry import BOLD, DETAIL, EDGE, GUIDE, oval, project, rounded, surface_normal
from scenes.redraws._sf import arc, capsule, plane, plate, smooth, squircle, turned

__all__ = ["BOLD", "DETAIL", "EDGE", "GUIDE", "arc", "capsule", "circle", "dial", "draw_on", "loop", "oval",
           "plate", "rods", "rounded", "slab", "smooth", "sphere", "squircle", "stadium", "turned", "xy", "xz",
           "yz", "ring_plate", "keycaps", "seam", "cut_break", "tube", "portrait", "profile_card", "card_reader", "hanging_key", "key_cabinet", "letter", "leaning", "clipboard", "pen", "vial", "tray", "wheel", "wheelchair", "monitor", "lens", "laptop", "wheelchair_mark", "joint_arm", "drawer_cabinet", "bolt_badge"]


def xz(x=0, y=0, z=0):
    """An upright plane facing +y (the viewer's lower left): u runs along +x, v up."""
    return plane((x, y, z), (1, 0, 0), (0, 0, 1))


def yz(x=0, y=0, z=0):
    """An upright plane facing +x (the viewer's lower right): u runs along -y, v up."""
    return plane((x, y, z), (0, -1, 0), (0, 0, 1))


def xy(x=0, y=0, z=0):
    """A horizontal plane: u runs along +x, v along +y."""
    return plane((x, y, z), (1, 0, 0), (0, 1, 0))


def slab(s, at, outline, depth, ink=EDGE, rim=True):
    """A plate whose visible face is `outline` on `at`, with its thickness behind the face."""
    n = surface_normal(at)
    return plate(s, at, outline, depth, tuple(-c for c in n), ink, rim)


def circle(cu, cv, r, a0=0, a1=360, n=48):
    return [(cu + r*cos(radians(a0 + (a1 - a0)*i/n)), cv + r*sin(radians(a0 + (a1 - a0)*i/n))) for i in range(n + 1)]


def loop(points):
    points = list(points)
    return points + points[:1]


def draw_on(s, at, points, ink=DETAIL, dashed=False, lift=.05):
    """Print a stroke of 2-D points on a face, a hair in front of it."""
    n = surface_normal(at)
    s.line([tuple(c + lift*k for c, k in zip(at(u, v), n)) for u, v in points], ink, dashed=dashed)


def cut_break():
    """End the checker's current stroke run, so the next strokes are judged on their own."""
    project((0.0, 0.0, 0.0))


def stadium(cu, cv, length, r, n=14):
    """Centerline of a chain link: two half circles joined by straight runs, along u."""
    a = length/2 - r
    return arc(cu + a, cv, r, -90, 90, n) + arc(cu - a, cv, r, 90, 270, n)


def ring_plate(s, at, outer, inner, depth, ink=EDGE):
    """A plate with one through hole, the far wall of the hole visible inside it."""
    n = surface_normal(at)
    back = tuple(-c*depth for c in n)
    shift = lambda p: (p[0] + back[0], p[1] + back[1], p[2] + back[2])
    fo = [at(u, v) for u, v in outer]
    fi = [at(u, v) for u, v in inner]
    ro, ri = [shift(p) for p in fo], [shift(p) for p in fi]
    parts = [Polygon([project(p) for p in fo]), Polygon([project(p) for p in ro])]
    for i in range(len(fo)):
        q = Polygon([project(fo[i-1]), project(fo[i]), project(ro[i]), project(ro[i-1])])
        if q.is_valid and q.area > 1e-4:
            parts.append(q)
    hole = Polygon([project(p) for p in fi]).intersection(Polygon([project(p) for p in ri]))
    body = unary_union(parts).difference(hole)
    s.layers.append((body.boundary, body, ink))
    s.line(loop(fo), ink)
    s.line(loop(fi), ink)
    return at


def _along(path3, proj, q):
    """The 3-D point of a polyline nearest to screen point q."""
    best, point = None, path3[0]
    for (a, b), (pa, pb) in zip(zip(path3, path3[1:]), zip(proj, proj[1:])):
        dx, dy = pb[0] - pa[0], pb[1] - pa[1]
        L = dx*dx + dy*dy
        t = 0 if L < 1e-12 else max(0, min(1, ((q[0] - pa[0])*dx + (q[1] - pa[1])*dy)/L))
        d = (pa[0] + t*dx - q[0])**2 + (pa[1] + t*dy - q[1])**2
        if best is None or d < best:
            best, point = d, tuple(a[k] + t*(b[k] - a[k]) for k in range(3))
    return point


def rods(s, paths, radius, inks=None):
    """Round rods along 3-D polylines that pass correctly over and under one another."""
    inks = inks or [EDGE]*len(paths)
    items = []
    for path, ink in zip(paths, inks):
        proj = [project(p) for p in path]
        cut_break()
        poly = LineString(proj).buffer(radius, quad_segs=12)
        depth = sum(sum(p) for p in path)/len(path)
        items.append((depth, path, proj, poly, ink))
    items.sort(key=lambda item: item[0])
    for _, _, _, poly, ink in items:
        s.layers.append((poly.boundary, poly, ink))
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            _, pi, qi, gi, ink = items[i]
            _, pj, qj, gj, _ = items[j]
            overlap = gi.intersection(gj)
            for part in getattr(overlap, "geoms", [overlap]):
                if part.is_empty or part.area < 1e-3:
                    continue
                c = part.representative_point()
                if sum(_along(pi, qi, (c.x, c.y))) > sum(_along(pj, qj, (c.x, c.y))):
                    region = part.buffer(radius*.8).intersection(gi)
                    s.layers.append((gi.boundary.intersection(region.buffer(.01)), region, ink))


def sphere(s, x, y, z, r, ink=EDGE):
    """A ball, as a turned solid so its outline is a true sphere's silhouette."""
    profile = [(max(.01, r*sin(radians(a))), -r*cos(radians(a))) for a in range(0, 181, 15)]
    return turned(s, profile, x, y, z, ink=ink, steps=3)


def dial(s, at, cu, cv, r, angle=60, ink=DETAIL, needle=BOLD, ticks=7):
    """A round gauge printed on a face: bezel, tick marks and one needle."""
    draw_on(s, at, circle(cu, cv, r), ink)
    for k in range(ticks):
        a = radians(200 - 220*k/(ticks - 1))
        draw_on(s, at, [(cu + r*.72*cos(a), cv + r*.72*sin(a)), (cu + r*.86*cos(a), cv + r*.86*sin(a))], ink)
    a = radians(angle)
    draw_on(s, at, [(cu, cv), (cu + r*.7*cos(a), cv + r*.7*sin(a))], needle)


def keycaps(s, x, y, z, cols, rows, size=8, gap=2.4, h=3, pressed=None, ink=EDGE):
    """A grid of square keycaps on a top face, back row first; one may be pressed (bold)."""
    for i, j in sorted(((i, j) for i in range(cols) for j in range(rows)), key=lambda k: k[0] + k[1]):
        down = pressed == (i, j)
        s.box(x + i*(size + gap), y + j*(size + gap), z, size, size, h - (1.4 if down else 0), max(.6, size*.12),
              BOLD if down else ink)


def seam(s, a, b, ink=DETAIL):
    s.line([a, b], ink)


def tube(s, points, radius, ink=EDGE):
    """A rod judged on its own by the isometric check (straight rods may run any way)."""
    cut_break()
    s.tube(points, radius, ink)
    cut_break()


# --- Account terminal: a desk card reader with a profile card standing in its slot -------------

def portrait(s, face, cu, cv, r, ink=DETAIL, empty=False):
    """A head-and-shoulders portrait printed in a rounded frame on a face."""
    draw_on(s, face, loop(rounded(cu - r, cv - r, 2*r, 2*r, r*.3)), ink)
    if not empty:
        draw_on(s, face, circle(cu, cv + r*.22, r*.3, n=28), ink)
        draw_on(s, face, arc(cu, cv - r, r*.62, 160, 20, 16), ink)


def profile_card(s, x, y, z, w=56, h=40, ink=EDGE, empty=False, rows=3):
    """An upright profile card (x-z plane) with portrait, detail rows and a barcode strip."""
    face = slab(s, xz(x, y, z), rounded(0, 0, w, h, 4), 2.2, ink)
    portrait(s, face, 12, h - 15, 8, DETAIL, empty)
    for k, length in enumerate((24, 18, 21)[:rows]):
        draw_on(s, face, [(25, h - 9 - 6*k), (25 + length, h - 9 - 6*k)], EDGE if k == 0 else DETAIL)
    for k in range(18):
        u = 5 + k*2.1
        draw_on(s, face, [(u, 4), (u, 8 if k % 3 else 9.5)], DETAIL)
    draw_on(s, face, loop(rounded(w - 13, 4, 8, 6, 1.5)), DETAIL)
    return face


def card_reader(s, led=1, cards=1, empty=False, keys=True):
    """A desk card reader: slot on top, keypad, display, status lights; the profile card stands in it.

    Returns the top-right corner of the front card, where a state badge belongs."""
    s.box(0, 0, 0, 78, 48, 16, 7)
    top = xy(0, 0, 16)
    draw_on(s, top, loop(rounded(8, 10, 62, 5, 2.4)), EDGE)
    for k in range(cards - 1, -1, -1):
        profile_card(s, 11 + 8*k, 14 - 3.5*k, 16 + 6*k, empty=empty and k == 0)
    draw_on(s, top, loop(rounded(8, 22, 26, 18, 2.5)), DETAIL)
    draw_on(s, top, [(12, 28), (28, 28)], DETAIL)
    draw_on(s, top, [(12, 33), (22, 33)], DETAIL)
    if keys:
        keycaps(s, 40, 21, 16, 4, 3, size=6, gap=2, h=1.8)
    front = xz(0, 48, 0)
    for k in range(3):
        draw_on(s, front, circle(10 + 7*k, 8, 1.6, n=16), BOLD if k == led else DETAIL)
    draw_on(s, front, [(52, 8), (70, 8)], DETAIL)
    return (67, 17, 56)


# --- Key cabinet ---------------------------------------------------------------------------------

def hanging_key(s, x, y, z, ink=EDGE, scale=1.0):
    """A key hanging in the x-z plane from a ring at (x, y, z): round bow, blade with cut teeth."""
    k = scale
    face = xz(0, y, 0)
    ring_plate(s, face, circle(x, z - 6*k, 4.2*k, n=28), circle(x, z - 6*k, 1.8*k, n=20), 1.4, ink)
    blade = [(x - 1.5*k, z - 10*k), (x + 1.5*k, z - 10*k), (x + 1.5*k, z - 14*k), (x + 3.2*k, z - 15*k),
             (x + 3.2*k, z - 17*k), (x + 1.5*k, z - 18*k), (x + 1.5*k, z - 20*k), (x + 2.8*k, z - 21*k),
             (x + 2.8*k, z - 23*k), (x + 1.5*k, z - 24*k), (x, z - 26*k), (x - 1.5*k, z - 24.5*k)]
    slab(s, face, blade, 1.4, ink)


def key_cabinet(s, missing=(), W=84, D=12, H=100):
    """An open wall key cabinet: three rows of hooks, a key on each unless missing."""
    back = slab(s, xz(0, 0, 0), rounded(0, 0, W, H, 3), 3)
    s.box(0, 0, 0, 4, D, H, 1.2)
    s.box(0, 0, 0, W, D, 4, 1.2)
    hooks = []
    for row in range(3):
        for col in range(3):
            hx, hz = 18 + col*24, 86 - row*29
            draw_on(s, back, [(hx - 6, hz + 6), (hx + 6, hz + 6)], DETAIL)
            tube(s, [(hx, 0, hz), (hx, 7, hz)], 1.1)
            hooks.append((col, row, hx, hz))
            if (col, row) not in missing:
                hanging_key(s, hx, 6, hz + 2, scale=1.25)
    s.box(0, 0, H - 4, W, D, 4, 1.2)
    s.box(W - 4, 0, 0, 4, D, H, 1.2)
    return {(c, r): (hx, hz) for c, r, hx, hz in hooks}


# --- Letters, clipboards, pens, vials -------------------------------------------------------------

def letter(s, face, kind, u, v, size, ink=BOLD):
    """A or B printed on a face, its baseline at v, size tall."""
    k = size
    if kind == "A":
        draw_on(s, face, [(u - .4*k, v), (u, v + k), (u + .4*k, v)], ink)
        draw_on(s, face, [(u - .22*k, v + .38*k), (u + .22*k, v + .38*k)], ink)
    else:
        bump = lambda cv, r: [(u - .3*k + .25*k + r*cos(radians(a)), cv + r*sin(radians(a))) for a in range(90, -91, -15)]
        draw_on(s, face, [(u - .3*k, v), (u - .3*k, v + k), (u - .05*k, v + k), *bump(v + .76*k, .24*k)[1:-1],
                          (u - .05*k, v + .52*k), (u - .3*k, v + .52*k)], ink)
        draw_on(s, face, [(u - .3*k, v + .52*k), (u, v + .52*k), *bump(v + .26*k, .26*k)[1:-1], (u, v), (u - .3*k, v)], ink)


def leaning(x=0, y=0, z=0, lean=.3):
    """A plane leaning back about the x axis, facing +y and up."""
    n = (1 + lean*lean) ** .5
    return plane((x, y, z), (1, 0, 0), (0, -lean/n, 1/n))


def clipboard(s, x=0, y=0, w=78, h=100, lean=.3, rows=8):
    """A clipboard leaning on its prop: board, sheet with ruled rows, spring clip. Returns the sheet face."""
    board_at = leaning(x, y, 0, lean)
    top = board_at(w*.5, h*.86)
    s.face([(x + w*.25, y - 30, 0), (x + w*.75, y - 30, 0), (top[0] + w*.25 - w*.5, top[1], top[2]),
            ][:0] or [(x + w*.3, y - 34, 0), (x + w*.7, y - 34, 0), (x + w*.7, top[1], top[2]), (x + w*.3, top[1], top[2])], EDGE)
    board = slab(s, board_at, rounded(0, 0, w, h, 5), 3)
    sheet = slab(s, leaning(x, y + .9, 0, lean), rounded(6, 6, w - 12, h - 16, 1.5), .5, EDGE)
    for k in range(rows):
        v = h - 26 - k*((h - 40)/rows)
        draw_on(s, sheet, [(13, v), (13 + (w - 26)*(.95 if k % 3 else .6), v)], DETAIL)
    clip = slab(s, leaning(x, y + 2.5, 0, lean), rounded(w/2 - 16, h - 14, 32, 12, 3), 3, EDGE)
    draw_on(s, clip, circle(w/2, h - 4, 3.6, n=24), EDGE)
    draw_on(s, clip, [(w/2 - 11, h - 10), (w/2 + 11, h - 10)], DETAIL)
    return sheet


def pen(s, a, b, r=2.2, ink=EDGE):
    """A pen from tip a to cap end b."""
    t = .12
    m = tuple(a[k] + (b[k] - a[k])*t for k in range(3))
    tube(s, [m, b], r, ink)
    tube(s, [a, m], r*.45, ink)


def vial(s, x, y, z, h=16, r=3.4, ink=EDGE):
    turned(s, [(r, 0), (r, h), (r + .9, h + 1), (r + .9, h + 3)], x, y, z, ink=ink, steps=2)
    s.ellipse(x, y, z + h + 3, r, r, DETAIL)


def tray(s, x, y, z, w, d, h=6, rim=2.4):
    """An open tray with a rim; returns the z of its floor."""
    s.box(x, y, z, w, d, h, 3)
    draw_on(s, xy(x, y, z + h), loop(rounded(rim, rim, w - 2*rim, d - 2*rim, 2)), EDGE)
    return z + h


def wheel(s, x, y, z, r, depth=2.6, spokes=12, rim=True, ink=EDGE):
    """A spoked wheel standing in the x-z plane, its outer face at y."""
    face = ring_plate(s, xz(0, y, 0), circle(x, z, r, n=60), circle(x, z, r - 2.6, n=60), depth, ink)
    for k in range(spokes):
        a = radians(360*k/spokes)
        draw_on(s, face, [(x + 2.4*cos(a), z + 2.4*sin(a)), (x + (r - 2.8)*cos(a), z + (r - 2.8)*sin(a))], DETAIL)
    draw_on(s, face, circle(x, z, 2.4, n=20), EDGE)
    if rim:
        s.line([(x + (r - 4.5)*cos(radians(t)), y + 2.2, z + (r - 4.5)*sin(radians(t))) for t in range(0, 361, 8)], EDGE)
    return face


def wheelchair(s, x=0, y=0):
    """A manual wheelchair facing +x: big rear wheels, sling seat and back, footplates, casters."""
    W = 34
    wheel(s, x + 22, y - 3, 26, 26, rim=False)
    for yy in (y + 4, y + W - 4):
        tube(s, [(x + 60, yy, 6), (x + 60, yy, 14)], 1.2)
    wheel(s, x + 60, y + 4, 5, 5, 1.6, 0, False)
    s.box(x + 18, y, 28, 36, W, 4, 2)
    slab(s, yz(x + 16, y + W, 32), rounded(0, 0, W, 30, 3), 3)
    for yy in (y + 1.5, y + W - 1.5):
        tube(s, [(x + 14, yy, 62), (x + 8, yy, 62)], 1.6)
        tube(s, [(x + 50, yy, 30), (x + 60, yy, 10)], 1.3)
        tube(s, [(x + 20, yy, 46), (x + 46, yy, 46), (x + 48, yy, 32)], 1.3)
    s.box(x + 56, y + 2, 7, 12, W - 4, 2, 1)
    wheel(s, x + 60, y + W - 4, 5, 5, 1.6, 0, False)
    wheel(s, x + 22, y + W + 5, 26, 26)


def monitor(s, x=0, y=0, w=110, h=70, lift=18):
    """A desktop display on a foot and neck; returns its screen face (origin at the panel's lower left)."""
    s.box(x + w/2 - 22, y - 18, 0, 44, 26, 3, 6)
    s.box(x + w/2 - 6, y - 10, 3, 12, 5, lift + 8, 2)
    face = slab(s, xz(x, y, lift), rounded(0, 0, w, h, 5), 5)
    draw_on(s, face, loop(rounded(4, 4, w - 8, h - 8, 2.4)), DETAIL)
    return face


def lens(s, cx, y, cz, r, handle=(1, -1), ink=BOLD):
    """A magnifier standing in the x-z plane at depth y: rim and a handle running down and out."""
    hu, hv = handle
    n = (hu*hu + hv*hv) ** .5
    hu, hv = hu/n, hv/n
    tube(s, [(cx + hu*(r + 1), y - 1.2, cz + hv*(r + 1)), (cx + hu*(r + 22), y - 1.2, cz + hv*(r + 22))], 2.8)
    ring_plate(s, xz(0, y, 0), circle(cx, cz, r), circle(cx, cz, r - 3.2), 2.4, ink)


def laptop(s, x=0, y=0, w=112, d=72, h=66, lean=.22, pressed=None):
    """An open laptop: keyboard deck with keycaps and trackpad, lid on a hinge. Returns the screen face."""
    s.box(x, y, 0, w, d, 5, 5)
    keycaps(s, x + 9, y + 8, 5, 12, 4, 6.4, 1.8, 1.6, pressed)
    draw_on(s, xy(x, y, 5), loop(rounded(w/2 - 18, d - 26, 36, 20, 3)), DETAIL)
    lid = slab(s, leaning(x, y + 2, 5, lean), rounded(0, 0, w, h, 5), 3.5)
    draw_on(s, lid, loop(rounded(5, 5, w - 10, h - 10, 2)), DETAIL)
    return lid


def wheelchair_mark(s, face, u, v, k=1.0, ink=BOLD):
    """The accessibility pictogram printed on a face: head, seated body and wheel."""
    draw_on(s, face, circle(u + 1*k, v + 15*k, 1.8*k, n=16), ink)
    draw_on(s, face, [(u, v + 12*k), (u, v + 5*k), (u + 7*k, v + 5*k), (u + 10*k, v - 1*k), (u + 12*k, v)], ink)
    draw_on(s, face, [(u, v + 9*k), (u + 6*k, v + 9*k)], ink)
    draw_on(s, face, arc(u + 1*k, v + 2*k, 6*k, 110, 340, 20), ink)


def joint_arm(s, points, r=3.2, ink=EDGE):
    """An articulated arm in one upright plane: rods between ball joints."""
    for a, b in zip(points, points[1:]):
        tube(s, [a, b], r, ink)
        sphere(s, *b, r*1.45, ink)


def drawer_cabinet(s, x=0, y=0, cols=2, rows=4, w=30, h=20, d=60, pulled=None, pull=34, cards=True):
    """A cabinet of drawers facing +y, card-catalogue style; one drawer may be pulled out.

    Returns (cabinet width, height, front y)."""
    W, H = cols*w + 6, rows*h + 6
    s.box(x, y, 0, W, d, H + 6, 2)
    front = xz(x, y + d, 0)
    drawn = []
    for j in range(rows):
        for i in range(cols):
            u, v = 3 + i*w, 6 + (rows - 1 - j)*h
            if (i, j) == pulled:
                drawn.append((u, v))
                continue
            draw_on(s, front, loop(rounded(u + 1, v + 1, w - 2, h - 2, 1.5)), EDGE)
            draw_on(s, front, loop(rounded(u + w/2 - 5, v + h - 8, 10, 3.4, 1.2)), DETAIL)
            draw_on(s, front, circle(u + w/2, v + 5, 1.2, n=12), DETAIL)
    for u, v in drawn:
        draw_on(s, front, loop(rounded(u + 1, v + 1, w - 2, h - 2, 1.5)), DETAIL)
        bx, by = x + u + 1, y + d - 8
        s.box(bx, by, v + 1, w - 2, pull + 8, h - 4, 1)
        if cards:
            for k in range(6):
                slab(s, xz(bx + 2.5, by + 10 + k*4.4, v + 2), rounded(0, 0, w - 7, h - 3 + (3 if k == 3 else 0), 1), .6,
                     BOLD if k == 3 else EDGE)
        s.box(bx - .5, by + pull + 6, v + .5, w - 1, 2.5, h - 3, 1)
        pf = xz(bx, by + pull + 8.5, v)
        draw_on(s, pf, loop(rounded(w/2 - 6, h - 9, 12, 3.6, 1.2)), EDGE)
    return W, H, y + d


def bolt_badge(s, x, y, z, r=10):
    """A badge coin with a lightning bolt drawn so its edges do not all share one slant."""
    from scenes.redraws._kit import coin
    coin(s, x, y, z, r, r*.22)
    k = r*.62
    bolt = [(.18, .88), (-.48, -.02), (-.04, .04), (-.22, -.88), (.5, .12), (.06, .06), (.18, .88)]
    cut_break()
    s.line([(x + u*k, y + .02, z + v*k) for u, v in bolt], BOLD)
