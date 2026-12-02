from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import Plane, circle, line

DESCRIPTION = "Two routes cross a tri-folded street map lying open, and a check badge stands at the end of the selected one."

W, D, RISE = 44, 92, 12


def panel(i):
    """The i-th map panel: each tilts about the y axis, alternating up and down like a folded map."""
    x0 = i*W
    z0, z1 = (0, RISE) if i % 2 == 0 else (RISE, 0)
    dz = (z1 - z0)/W
    k = (1 + dz*dz) ** .5
    return Plane((x0, D, z0), (1, 0, dz), (0, -1, 0), (-dz/k, 0, 1/k))


def at(u, v):
    """A point on the unfolded map at u across (0..3W) and v away from the viewer."""
    i = min(int(u // W), 2)
    return panel(i).at(u - i*W, v, .02)


def path(s, points, ink, dashed=False):
    dense = []
    for (u0, v0), (u1, v1) in zip(points, points[1:]):
        steps = max(2, int(abs(u1 - u0) + abs(v1 - v0))//4)
        dense += [(u0 + (u1 - u0)*t/steps, v0 + (v1 - v0)*t/steps) for t in range(steps)]
    dense.append(points[-1])
    s.line([at(u, v) for u, v in dense], ink, dashed)


def draw(s):
    for i in range(3):
        p = panel(i)
        s.face([p.at(0, 0), p.at(W, 0), p.at(W, D), p.at(0, D)], EDGE)
    for v in (18, 46, 74):
        path(s, [(3, v), (3*W - 3, v)], GUIDE)
    for u in (14, 58, 104):
        path(s, [(u, 4), (u, D - 4)], GUIDE)
    path(s, [(14, 18), (14, 74), (104, 74), (104, 46)], DETAIL, dashed=True)
    path(s, [(14, 18), (58, 18), (58, 46), (104, 46)], BOLD)
    start = at(14, 18)
    s.disk(start[0], start[1], start[2], 3.5, 3.5, 2.5)
    end = at(104, 46)
    s.tube([end, (end[0], end[1], end[2] + 16)], 1)
    badge(s, "check", end[0], end[1], end[2] + 28, 11)
