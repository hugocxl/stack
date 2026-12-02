from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, key_card, rrect, seg, service_bell

DESCRIPTION = "A low reception counter holds a service bell and a room key card laid out at its open end."


def draw(s):
    W, D, H = 150, 40, 40
    s.box(0, 0, 0, W, D, H, 2)
    s.box(-3, -3, H, W + 6, D + 6, 4, 1.5)
    f = fy(0, D, 0)
    for k in range(6):
        seg(s, f, (8 + k*24, 4), (8 + k*24, H - 6))
    rrect(s, f, 4, 4, W - 8, H - 10, 1.5, DETAIL)
    service_bell(s, 30, 18, H + 4)
    key_card(s, 100, 10, H + 4, ink=BOLD)
    s.box(64, 8, H + 4, 26, 20, 3, 1)
