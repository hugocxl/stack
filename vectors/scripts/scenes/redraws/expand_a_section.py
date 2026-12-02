from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect

DESCRIPTION = "A filing cabinet has one drawer pulled open, showing the hanging folders inside."


def draw(s):
    w, d, h = 46, 40, 88
    s.box(0, 0, 0, w, d, h, 1.5)
    s.box(-1, -1, h, w + 2, d + 2, 2.5, 1)
    front = fy(0, d, 0)
    rows = [(4, 18), (24, 18), (64, 18)]
    for v, rh in rows:
        rrect(s, front, 3, v, w - 6, rh, 1.2, DETAIL)
        s.line([front(w/2 - 7, v + rh*.66), front(w/2 + 7, v + rh*.66)], DETAIL)
        rrect(s, front, w/2 - 4, v + rh*.3, 8, 3.4, .8, DETAIL)
    rrect(s, front, 3, 44, w - 6, 18, 1.2, DETAIL)
    # The open drawer: a deep tray with hanging folders, its front plate pulled toward the viewer.
    out = 30
    s.box(3, d - 2, 46, w - 6, out, 14, 1)
    top = 60
    for y in range(d + 2, d + out - 1, 4):
        s.face([(5, y, top - 2), (w - 5, y, top - 2), (w - 5, y, top + 2.5), (5, y, top + 2.5)], EDGE)
        tab = 8 + (y*7) % 22
        s.face([(tab, y, top + 2.5), (tab + 9, y, top + 2.5), (tab + 8, y, top + 5), (tab + 1, y, top + 5)], DETAIL)
    s.box(2, d + out - 2, 44, w - 4, 3, 18, 1)
    f = fy(2, d + out + 1, 44)
    rrect(s, f, w/2 - 6, 9.5, 12, 3.6, 1, BOLD)
