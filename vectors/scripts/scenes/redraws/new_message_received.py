from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A curbside mailbox on its post has its flag raised and its door open, a fresh envelope sticking out.'


def draw(s):
    post(s, 30, 30, 0, 52, 3)
    slab(s, 14, 14, 0, 32, 32, 2, 3)
    from scenes.redraws._sf import plate
    L = 90
    sd = side(s, 60, 60, 52)
    bar = [(0, 0), (42, 0), (42, 20)] + [(21 + 21*cos(radians(a)), 20 + 21*sin(radians(a))) for a in range(0, 181, 10)] + [(0, 20)]
    s.face([(0, 18, 52), (0, 60, 52), (0, 60, 72), (0, 18, 72)]) if False else None
    back = side(s, 0, 60, 52)
    back.plate(bar, 2)
    for k in range(L//10):
        pass
    pts = [(0, 18 + 0, 52)]
    s.face([(0, 60, 52), (L, 60, 52), (L, 60, 72), (0, 60, 72)])
    s.face([(0, 18, 72), (L, 18, 72), (L, 60, 72), (0, 60, 72)]) if False else None
    arcs = [(21 + 21*cos(radians(a)), 20 + 21*sin(radians(a))) for a in range(0, 181, 10)]
    s.layers  # body top
    top_pts = [(0, 60 - u, 52 + v) for u, v in arcs]
    for i in range(len(arcs) - 1):
        (u0, v0), (u1, v1) = arcs[i], arcs[i + 1]
        s.face([(0, 60 - u0, 52 + v0), (L, 60 - u0, 52 + v0), (L, 60 - u1, 52 + v1), (0, 60 - u1, 52 + v1)], EDGE) if i == 99 else None
    from shapely.geometry import MultiPoint
    hull = MultiPoint([__import__('geometry').project((x, 60 - u, 52 + v)) for x in (0, L) for u, v in arcs + [(0, 0), (42, 0)]]).convex_hull
    s.layers.append((hull.boundary, hull, EDGE))
    fr = side(s, L, 60, 52)
    s.face([(L, 60, 52), (L, 18, 52), (L, 18, 72), (L, 60, 72)]) if False else None
    env = front(s, L - 4, 30, 56)
    for k in range(4):
        s.line([(8 + k*20, 60, 52 + 2), (8 + k*20, 60, 72)], GUIDE) if False else None
    door = F(s, (L, 60, 52), (0, -1, 0), (0, 0, 1))
    dz = F(s, (L, 60, 52), (0, -1, 0), (1, 0, 0))
    dz.plate(bar, 2, EDGE)
    e = top(s, L - 8, 46, 54)
    e.raised(rr(30, 24, 1), 1.2, BOLD).line([(0, 24), (15, 12), (30, 24)], BOLD)
    s.tube([(30, 60, 64), (30, 64, 64)], 1.6)
    fl = side(s, 46, 64, 60)
    fl.plate([(0, 0), (4, 0), (4, 30), (18, 30), (18, 40), (0, 40)], 1.6, BOLD)
