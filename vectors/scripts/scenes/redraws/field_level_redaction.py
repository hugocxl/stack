from scenes.redraws._s3 import BOLD, DETAIL, EDGE, drum_y, fz, oval, seg

DESCRIPTION = "A redaction tape dispenser is drawn across one line of a printed record, leaving a solid bar over it."


def draw(s):
    W, D = 84, 110
    s.face([(0, 0, 0), (W, 0, 0), (W, D, 0), (0, D, 0)], EDGE)
    page = fz(0, 0, 0)
    for k, v in enumerate(range(12, D - 8, 8)):
        if k == 6:
            s.box(8, v - 2.4, 0, 50, 4.8, .8, .4, ink=BOLD)
            continue
        seg(s, page, (8, v), (W - 10 - (k % 3)*10, v))
    # The dispenser: a shell around a reel, its tip at the end of the bar.
    s.box(56, 54, 0, 26, 18, 14, 6)
    end = drum_y(s, 54, 72.5, 69, 7, 5)
    s.line([end(a, b) for a, b in oval(0, 0, 2, 2, count=20)], DETAIL)
    s.box(52, 58, 0, 6, 8, 3, 1)
