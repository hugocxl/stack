from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect, seg

DESCRIPTION = "A five-compartment Leitner box files flashcards by how well they are known, one card lifted from the first section."


def draw(s):
    widths = [12, 16, 22, 28, 34]
    W, D, H = sum(widths) + 6*3, 52, 20
    s.box(0, 0, 0, W, D, H, 1.5)
    x = 3
    for k, w in enumerate(widths):
        n = max(2, w//4)
        for i in range(n):
            y = 6 + i*(D - 12)/n
            if k == 0 and i == 1:
                continue
            s.face([(x + 1, y, H - 8), (x + w - 1, y, H - 8), (x + w - 1, y, H + 8), (x + 1, y, H + 8)], EDGE)
        x += w + 3
        if k < 4:
            s.box(x - 3, 2, 0, 3, D - 4, H + 12, .6)
    f = fy(0, D, 0)
    x = 3
    for w in widths:
        rrect(s, f, x + w/2 - 3, 8, 6, 4, 1, DETAIL)
        x += w + 3
    # The lifted card, upright above its slot, with a question mark.
    y = 6 + (D - 12)/3
    s.face([(1, y, H + 24), (40, y, H + 24), (40, y, H + 52), (1, y, H + 52)], BOLD)
    q = lambda u, v: (u, y + .02, v)
    s.line([q(16, H + 44), q(18, H + 47), q(23, H + 47), q(25, H + 44), q(20.5, H + 39), q(20.5, H + 36)], BOLD)
    s.line([q(20.5, H + 31), q(20.5, H + 32)], BOLD)
