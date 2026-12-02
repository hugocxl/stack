"""Check that every figure is drawn in isometric projection.

Isometric drawing reads only when every surface lies on one of the three axis planes, or
tilts about a single horizontal axis like a roof or a laptop lid. A surface turned in plan
by any other angle, tilted about two axes, or facing the viewer flat reads as 2-D artwork
pasted into the scene.

The check draws each figure with a tracer on `geometry.project`: every run of projected
points is one stroke or face, so its 3-D plane is fitted and classified. Straight strokes
may run in any direction (an arrow across the floor, a diagonal brace); only planar outlines
are judged.

    python scripts/isometric.py                  # every figure
    python scripts/isometric.py --only a,b,c     # some figures
    python scripts/isometric.py --report out.json
"""
import argparse
import json
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geometry  # noqa: E402

LIMIT = .02           # share of planar outline length allowed off the isometric planes
AXIS = .06            # a normal component below this counts as zero
VIEWER = tuple(1/math.sqrt(3) for _ in range(3))

_project = geometry.project
_run = {"key": None, "points": []}
_length = Counter()


def _flush():
    points, _run["points"] = _run["points"], []
    if len(points) < 3:
        return
    projected = [_project(p) for p in points]
    length = sum(math.dist(a, b) for a, b in zip(projected, projected[1:]))
    if length < 4:
        return
    nx = ny = nz = 0.0
    for (x1, y1, z1), (x2, y2, z2) in zip(points, points[1:] + points[:1]):
        nx += (y1 - y2)*(z1 + z2)
        ny += (z1 - z2)*(x1 + x2)
        nz += (x1 - x2)*(y1 + y2)
    norm = math.sqrt(nx*nx + ny*ny + nz*nz)
    extent = max(math.dist(points[0], p) for p in points)
    if norm < 1e-6*max(extent, 1)**2:
        return                                   # a straight stroke
    n = (nx/norm, ny/norm, nz/norm)
    if max(abs(sum((p[i] - points[0][i])*n[i] for i in range(3))) for p in points) > .02*extent + .05:
        return                                   # not planar: a curved body or a path
    if abs(sum(a*b for a, b in zip(n, VIEWER))) > .97:
        _length["viewer-facing"] += length
        return
    zeros = sum(abs(c) < AXIS for c in n)
    if zeros >= 2 and _spun(points, n):
        _length["turned"] += length
    elif zeros >= 2:
        _length["axis"] += length
    elif zeros == 1 and abs(n[2]) >= AXIS and _spun(points, n):
        _length["turned"] += length
    elif zeros == 1 and abs(n[2]) >= AXIS:
        _length["tilted"] += length              # tilted about one horizontal axis: fine
    else:
        _length["turned"] += length


def _plane_basis(n):
    """Two in-plane directions that an unspun outline's edges follow: the plane's own axes.

    On an axis plane they are the two scene axes in it; on a plane tilted about one horizontal
    axis they are that axis and the line of steepest slope."""
    zeros = [abs(c) < AXIS for c in n]
    if sum(zeros) >= 2:
        drop = max(range(3), key=lambda i: abs(n[i]))
        return [tuple(1.0 if j == i else 0.0 for j in range(3)) for i in range(3) if i != drop]
    hinge = (1.0, 0.0, 0.0) if zeros[0] else (0.0, 1.0, 0.0)
    slope = (n[1]*hinge[2] - n[2]*hinge[1], n[2]*hinge[0] - n[0]*hinge[2], n[0]*hinge[1] - n[1]*hinge[0])
    return [hinge, slope]


def _spun(points, n):
    """True when an outline is a rectangle or polygon spun within its plane: all its long edges
    share one angle (mod 90 degrees) that is off the plane's own axes."""
    e1, e2 = _plane_basis(n)
    flat = [(sum(p[i]*e1[i] for i in range(3)), sum(p[i]*e2[i] for i in range(3))) for p in points]
    points = [(u, v, 0.0) for u, v in flat]
    a, b = 0, 1
    angles = []
    start = 0
    for i in range(1, len(points) + 1):
        p, q = points[start], points[i % len(points)]
        if i < len(points):
            r = points[(i + 1) % len(points)]
            d1 = (q[a] - p[a], q[b] - p[b]); d2 = (r[a] - q[a], r[b] - q[b])
            if abs(d1[0]*d2[1] - d1[1]*d2[0]) < 1e-3*(math.hypot(*d1)*math.hypot(*d2) + 1e-9):
                continue                         # still the same straight edge
        edge = (q[a] - p[a], q[b] - p[b])
        if math.hypot(*edge) >= 6:
            angles.append(math.degrees(math.atan2(edge[1], edge[0])) % 90)
        start = i % len(points)
    if len(angles) < 3:
        return False
    mean = math.degrees(math.atan2(sum(math.sin(math.radians(4*x)) for x in angles),
                                   sum(math.cos(math.radians(4*x)) for x in angles)))/4 % 90
    spread = max(min(abs(x - mean), 90 - abs(x - mean)) for x in angles)
    return spread < 4 and min(mean, 90 - mean) > 5


def _traced(point):
    frame = sys._getframe(1)
    key = (id(frame), frame.f_code)
    if key != _run["key"]:
        _flush()
        _run["key"] = key
    _run["points"].append(tuple(map(float, point)))
    return _project(point)


def figures():
    import build
    from expansion import packs
    from scenes.redraws import REDRAWS
    drawn = {}
    for _, collection in build.COLLECTIONS:
        for draw, title, _ in collection:
            drawn[build.slug(title)] = REDRAWS.get(build.slug(title), (draw, None))[0]
    for _, identifier, _, _, _, draw in packs():
        drawn[identifier] = REDRAWS.get(identifier, (draw, None))[0]
    return drawn


def measure(draw):
    for continuous in (True, False):
        geometry.CONTINUOUS[0] = continuous
        _length.clear()
        _run.update(key=None, points=[])
        try:
            draw(geometry.Scene())
            _flush()
            break
        except Exception:
            if not continuous:
                raise
        finally:
            geometry.CONTINUOUS[0] = True
    total = sum(_length.values()) or 1
    return {k: round(v/total, 3) for k, v in _length.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", help="Comma-separated figure IDs.")
    parser.add_argument("--report", help="Write every figure's measurements to this JSON file.")
    args = parser.parse_args()
    geometry.project = _traced
    solid = geometry.Scene.solid

    def traced_solid(self, foot, z, h, *args, **kwargs):
        ring = [(float(x), float(y), float(z)) for x, y in foot]
        if len(ring) >= 3 and _spun(ring, (0, 0, 1)):
            _length["turned"] += sum(math.dist(_project(p), _project(q)) for p, q in zip(ring, ring[1:]))
        return solid(self, foot, z, h, *args, **kwargs)
    geometry.Scene.solid = traced_solid
    drawn = figures()
    only = set(args.only.split(",")) if args.only else None
    report, failing = {}, []
    for identifier, draw in sorted(drawn.items()):
        if only and identifier not in only:
            continue
        try:
            shares = measure(draw)
        except Exception as error:
            shares = {"error": str(error)[:200]}
        report[identifier] = shares
        if "error" in shares:
            failing.append((identifier, shares))
            continue
        off = shares.get("turned", 0) + shares.get("viewer-facing", 0)
        if off > LIMIT:
            failing.append((identifier, shares))
    if args.report:
        Path(args.report).write_text(json.dumps(report, indent=1))
    for identifier, shares in failing:
        if "error" in shares:
            print(f"{identifier}: could not draw: {shares['error']}")
            continue
        print(f"{identifier}: turned {shares.get('turned', 0):.0%}, viewer-facing {shares.get('viewer-facing', 0):.0%}")
    print(f"{len(report) - len(failing)} of {len(report)} figures are isometric.")
    if failing:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
