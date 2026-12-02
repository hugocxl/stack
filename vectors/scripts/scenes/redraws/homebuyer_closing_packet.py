from geometry import DETAIL, EDGE
from scenes.redraws._w2 import chart_line, rule, upright_face
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fz, oval, seg

DESCRIPTION = "A closing folder lies open on the desk with a signed contract, a pen and a ring of house keys on top."


# Shared with other figures.
def house_emblem(s, point, x, z, size, ink=EDGE):
    """Print a gable, walls and doorway on a document surface."""
    def stroke(vertices):
        s.line([point(x + u*size, z + v*size) for u, v in vertices], ink)

    stroke([(-1, .05), (0, .92), (1, .05)])
    stroke([(-.77, .25), (-.77, -.72), (.77, -.72), (.77, .25)])
    stroke([(-.19, -.72), (-.19, -.15), (.19, -.15), (.19, -.72)])


def signature(s, point, x, z, width):
    rule(s, point, x, z, width)
    chart_line(s, point, [(x + width*u, z + width*v) for u, v in
                          ((.07, .04), (.22, .18), (.27, .16), (.20, .03),
                           (.33, .09), (.42, .055), (.68, .10))], EDGE)


def draw(s):
    W, D = 70, 92
    s.box(0, 0, 0, 2*W + 4, D, 2, 1.5)
    for x0 in (2, W + 4):
        s.box(x0, 3, 2, W - 4, D - 6, 2, .8)
    left = fz(2, 3, 4)
    for v in range(12, 70, 7):
        seg(s, left, (8, v), (W - 14, v))
    page = fz(W + 4, 3, 4)
    for v in range(10, 50, 7):
        seg(s, page, (8, v), (W - 14, v))
    seg(s, page, (8, 70), (40, 70), EDGE)
    s.line([page(10, 68), page(16, 62), page(20, 67), page(26, 61), page(30, 66), page(38, 64)], BOLD)
    s.tube([(W + 40, 82, 6), (W + 66, 52, 6)], 1.8)
    # The key ring and keys on the left page.
    s.line([(28 + a, 64 + b, 4.4) for a, b in oval(0, 0, 8, 8, count=40)], EDGE)
    for dx, dy, L in ((6, 6, 18), (-6, 8, 14)):
        x, y = 28 + dx, 64 + dy
        s.box(x - 2, y, 4.4, 4, L, 1.4, .8)
        s.line([(x + 2, y + L - 6, 5.8), (x + 4, y + L - 4, 5.8)], DETAIL)
    s.box(10, 50, 4.4, 14, 10, 4, 2)
