from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "On an image tile, a stepped pixel edge on one half turns into a smooth curve with two square Bézier anchors on the other."


def draw(s):
    tile = top(s, 0, 100, 0)
    tile.plate([(0, 0), (140, 0), (140, 100), (0, 100)], 6)
    tile.line([(70, 6), (70, 94)], GUIDE, dashed=True)
    steps = [(8, 20), (20, 20), (20, 32), (32, 32), (32, 46), (44, 46), (44, 60), (56, 60), (56, 72), (70, 72)]
    for i in range(0, len(steps) - 1, 2):
        (a, b), (c, d) = steps[i], steps[i + 1]
        tile.rect(a, b - 12, 12, 12, 0, GUIDE)
    tile.line(steps, EDGE)
    from scenes.redraws._s9 import arc_pts
    curve = [(70 + t, 72 - 52*(t/60)**1.6 + 0) for t in range(0, 61, 2)]
    curve = [(70 + 60*t, 72 + (20 - 72)*(3*t*t - 2*t**3) + 30*t*(1 - t)) for t in [k/30 for k in range(31)]]
    tile.line(curve, BOLD)
    for (ax, ay), (hx, hy) in (((70, 72), (90, 76)), ((130, 20), (112, 16))):
        tile.line([(ax, ay), (hx, hy)], DETAIL)
        tile.circle(hx, hy, 1.8, DETAIL)
        tile.key(ax - 3.5, ay - 3.5, 7, 7, 2, .6)
