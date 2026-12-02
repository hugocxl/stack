from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A gravel path winds across a park lawn past three small story posts, each carrying a speech-bubble plaque, the nearest outlined in bold.'


def draw(s):
    b = slab(s, 0, 0, 0, 170, 120, 4, 8)
    t = b.top
    path = [(8, 100), (40, 92), (70, 70), (96, 54), (120, 40), (160, 30)]
    t.line([(x, y + 7) for x, y in path], EDGE)
    t.line([(x, y - 7) for x, y in path], EDGE)
    for i in range(18):
        q = i/17
        k = min(int(q*5), 4)
        (x0, y0), (x1, y1) = path[k], path[k + 1]
        u = q*5 - k
        t.circle(x0 + (x1 - x0)*u + (i % 3 - 1)*2.5, y0 + (y1 - y0)*u + (i % 2)*2, .6, GUIDE)
    for (x, y), ink in (((30, 76), EDGE), ((96, 80), EDGE), ((126, 18), BOLD)):
        py = 120 - y
        post(s, x, py, 4, 30, 1.4)
        sg = lean(s, x - 15, py + 1, 30, 20)
        sg.plate(bubble_outline(30, 20, left=True, tail=5), 2, ink)
        sg.rules(6, 13, [18, 11], 5)
