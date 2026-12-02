from geometry import DETAIL, EDGE
from scenes.redraws._w2 import chart_marker, folded_sheet, rule

DESCRIPTION = "A tabletop microphone sits beside a note strip unrolling from its roll in clear paragraph blocks."


def notes_sheet(s):
    """A folded-corner notes sheet leaning back on its lower edge; returns its face mapping (x, z)."""
    def point(x, z):
        return x, -.34*z, .94*z

    folded_sheet(s, point, 88, 99, depth=6)
    rule(s, point, 13, 80, 36, EDGE)
    rule(s, point, 13, 73, 52, DETAIL)
    return point


def note_groups(s, point):
    for z, length in ((59, 51), (49, 40), (31, 51), (21, 36)):
        chart_marker(s, point, 16, z, 1.65, EDGE)
        rule(s, point, 23, z, length, EDGE if z in (59, 31) else DETAIL)


def draw(s):
    from scenes.redraws._s4 import BOLD, DETAIL, EDGE, G, lean, lines, mic, path, slab, squircle
    s.box(-6, -10, 0, 30, 30, 26, 6)
    s.tube([(9, 5, 26), (9, 5, 34)], 6)
    from scenes.redraws._s4 import paper_roll
    paper_roll(s, -6, -10, 26, 10, 30)
    g = G(0, 150, 0.01)
    sheet_pts = [(0, 0), (40, 0), (40, 134), (0, 134)]
    slab(s, g, sheet_pts, .8)
    for k in range(4):
        lines(s, g, 5, 120 - k*30, [28, 24, 30], 6, EDGE if k == 1 else DETAIL)
    path(s, g, [(5, 90), (33, 90)], BOLD)
    mic(s, 90, 80, 0, 46, 9)
