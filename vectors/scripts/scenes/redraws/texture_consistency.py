from math import sin

from scenes.redraws._s9 import BOLD, DETAIL, EDGE, front, top

DESCRIPTION = "A material swatch drapes over the edge of a sample block, its flowing grain continuing across the fold."


def draw(s):
    W, D, H = 110, 70, 46
    s.box(0, 0, 0, W, D, H, 3)
    # the swatch lies on the top and hangs down the front face
    x0, x1 = 22, 82
    lid = top(s, 0, D, H)
    lid.plate([(x0, 0), (x1, 0), (x1, 52), (x0, 52)], 1.2)
    hang = front(s, 0, D + 1.2, 0)
    hang.plate([(x0, 10), (x1, 10), (x1, H + 1.2), (x0, H + 1.2)], 1.2)
    for i, x in enumerate(range(x0 + 6, x1 - 2, 8)):
        ink = BOLD if i == 3 else DETAIL
        wave = lambda t: x + 2.4*sin(t/7)
        lid.line([(wave(t), 52 - t) for t in range(1, 53, 2)], ink)
        hang.line([(wave(52 + t), H + 1.2 - t) for t in range(0, int(H - 8), 2)], ink)
    # sample tabs on the block
    side = front(s, 0, D, 0)
    s.line([(W, D - 12, 8), (W, 12, 8)], DETAIL)
    s.line([(W, D - 12, 14), (W, 30, 14)], DETAIL)
