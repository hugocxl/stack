from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE

DESCRIPTION = "One railway track runs into a switch that splits it into three diverging tracks."


def track(s, path, ink=EDGE, sleepers=True):
    """Two rails offset along y from a centreline of (x, y) points, with sleepers."""
    if sleepers:
        for i in range(0, len(path), 2):
            x, y = path[i]
            s.box(x - 1.5, y - 9, 0, 3, 18, 1.6, .4, ink=DETAIL)
    for off in (-5, 5):
        s.line([(x, y + off, 1.6) for x, y in path], ink)
        s.line([(x, y + off + 1.2, 1.6) for x, y in path], ink)


def draw(s):
    main = [(x, 0) for x in range(0, 62, 6)]
    track(s, main)
    for k, bend in enumerate((-1, 0, 1)):
        pts = []
        for i in range(0, 15):
            x = 60 + i*6
            t = min(i/8, 1)
            y = bend*36*(3*t*t - 2*t*t*t)
            pts.append((x, y))
        track(s, pts, BOLD if bend == 0 else EDGE)
    for x in (54, 60):
        s.box(x - 2, -12, 2, 4, 4, 10, .8)
    s.box(46, -18, 0, 12, 8, 6, 1)
    s.tube([(52, -14, 6), (58, -8, 20)], 1.4)
