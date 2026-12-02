from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, top, tray

DESCRIPTION = "An empty wire desk tray sits cleared of every paper, a check badge showing the inbox is caught up."


def mesh(s, floor, w, d, h):
    x, y, z = floor(0, 0)
    for k in range(1, 12):
        s.line([(x + k*w/12, y, z), (x + k*w/12, y + d, z)], DETAIL)
    for k in range(1, 8):
        s.line([(x, y + k*d/8, z), (x + w, y + k*d/8, z)], DETAIL)


def draw(s):
    tray(s, 0, 0, 0, 80, 100, 14, 1.4, mesh)
    for k in range(1, 12):
        s.line([(k*80/12, 100, 1), (k*80/12, 100, 13)], DETAIL)
    for k in range(1, 14):
        s.line([(80, k*100/14, 1), (80, k*100/14, 13)], DETAIL)
    badge(s, "check", 64, 74, 34, 12)
