from geometry import BOLD, DETAIL, EDGE

DESCRIPTION = "A route crosses the folds of a wayfinding map to a festival stage."


def folded_map(s):
    """Lay an accordion map open on the table, its three panels tilting about their folds.

    Returns point(x, v): x along the map (folds at 29 and 58), v up the sheet away from the viewer."""
    folds = ((0, 0), (29, 9), (58, 0), (87, 9))

    def point(x, v):
        index = min(2, max(0, int(x // 29)))
        left, z0 = folds[index]
        right, z1 = folds[index + 1]
        return (x, 56 - v*1.15, z0 + (z1 - z0) * (x - left) / (right - left))

    for (left, _), (right, _) in zip(folds, folds[1:]):
        face = [point(left, 0), point(right, 0), point(right, 56), point(left, 56)]
        s.face([(x, y, z - 1.4) for x, y, z in face])
        s.face(face)
    return point


def map_path(s, point, points, ink=BOLD, *, dashed=False):
    """Keep every segment on the paper, including where it crosses a fold."""
    path = [points[0]]
    for (x0, v0), (x1, v1) in zip(points, points[1:]):
        between = [x for x in (29, 58) if min(x0, x1) < x < max(x0, x1)]
        for x in sorted(between, reverse=x1 < x0):
            path.append((x, v0 + (v1 - v0) * (x - x0) / (x1 - x0)))
        path.append((x1, v1))
    s.line([point(*p) for p in path], ink, dashed)


def draw(s):
    point = folded_map(s)
    map_path(s, point, [(7, 12), (18, 12), (22, 29), (34, 29),
                        (42, 19), (55, 19), (62, 24), (72, 24), (72, 31)])
    map_path(s, point, [(61, 31), (84, 31), (84, 50), (61, 50), (61, 31)], EDGE)
    map_path(s, point, [(61, 46), (84, 46)], EDGE)
    for a, b, c in ((69, 66, 64), (76, 79, 81)):
        map_path(s, point, [(a, 46), (b, 39), (c, 36), (b, 31)], EDGE)
    map_path(s, point, [(4, 41), (13, 45), (24, 43)], DETAIL)
    map_path(s, point, [(62, 11), (70, 15), (83, 15)], DETAIL)
    x, y, z = point(72, 31)
    from scenes.redraws._s4 import pin
    pin(s, x, y, z, 6, BOLD)
