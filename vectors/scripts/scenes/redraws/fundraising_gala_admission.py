from scenes.redraws._s3 import BOLD, DETAIL, EDGE, post, turned

DESCRIPTION = "Brass stanchions on round bases hold a velvet rope, one end unhooked to admit guests."


def stanchion(s, x, y, ink=EDGE):
    turned(s, [(.1, 0), (12, 0), (12, 2), (5, 4), (2.4, 6)], x, y, 0, ink=ink, steps=2)
    post(s, x, y, 6, 52, 2.4, ink)
    turned(s, [(.1, 0), (4, 1), (4.4, 4), (.1, 7)], x, y, 58, ink=ink, steps=2)


def sag(a, b, drop=10, n=12):
    pts = []
    for i in range(n + 1):
        t = i/n
        pts.append((a[0] + (b[0] - a[0])*t, a[1] + (b[1] - a[1])*t, a[2] + (b[2] - a[2])*t - drop*4*t*(1 - t)))
    return pts


def draw(s):
    stanchion(s, 0, 0)
    s.tube(sag((0, 2, 52), (60, 2, 52)), 2)
    stanchion(s, 60, 0)
    s.tube(sag((62, 0, 52), (62, 50, 52)), 2)
    stanchion(s, 60, 50)
    # The loose end hangs down from the last post.
    s.tube([(62, 52, 52), (66, 52, 40), (68, 52, 24), (68, 52, 16)], 2, BOLD)
    s.disk(68, 52, 12, 2.6, 2.6, 5, ink=BOLD)
    stanchion(s, 120, 50)
