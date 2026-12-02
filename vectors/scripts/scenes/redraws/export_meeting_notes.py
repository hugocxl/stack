from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, fz, rrect, seg, tilt

DESCRIPTION = "A compact printer feeds a ruled sheet of meeting notes out through its top slot."


def draw(s):
    W, D, H = 84, 56, 30
    s.box(0, 0, 0, W, D, H, 4)
    top = fz(0, 0, H)
    rrect(s, top, 8, 8, W - 16, 10, 1.5, DETAIL)
    front = fy(0, D, 0)
    rrect(s, front, 10, 6, W - 20, 8, 1.5, DETAIL)
    rrect(s, front, W - 18, 20, 8, 4, 1, BOLD)
    seg(s, front, (10, 22), (30, 22))
    # The sheet rises from the slot and leans back.
    sheet = tilt(12, 13, H, 70)
    s.face([sheet(u, v) for u, v in [(0, 0), (60, 0), (60, 52), (0, 52)]], EDGE)
    for k, v in enumerate(range(44, 6, -6)):
        seg(s, sheet, (6, v), (6 + (44 if k % 3 else 30), v), BOLD if k == 0 else DETAIL)
