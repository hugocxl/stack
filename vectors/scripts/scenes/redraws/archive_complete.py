from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, rounded, xz, yz

DESCRIPTION = "A closed archive banker box with hand holes and a brass label holder on its end is strapped shut, a check badge above its lid."


def banker_box(s, strap=True, label=True):
    W, D, H = 110, 70, 54
    s.box(0, 0, 0, W, D, H - 6, 2)
    s.box(-2, -2, H - 12, W + 4, D + 4, 12, 2)
    front = xz(0, D, 0)
    side = yz(W, D, 0)
    for face, w in ((front, W), (side, D)):
        draw_on(s, face, loop(rounded(w/2 - 12, H - 24, 24, 7, 3.5)), EDGE)
    if label:
        draw_on(s, side, loop(rounded(D/2 - 15, 10, 30, 16, 1.5)), EDGE)
        draw_on(s, side, [(D/2 - 10, 18), (D/2 + 8, 18)], DETAIL)
    if strap:
        lid_front = xz(0, D + 2, 0)
        for u in (24, 32):
            draw_on(s, lid_front, [(u, 0), (u, H)], BOLD if strap == "bold" else DETAIL)
        s.line([(24, D + 2, H), (24, -2, H)], DETAIL)
        s.line([(32, D + 2, H), (32, -2, H)], DETAIL)
    return W, D, H


def draw(s):
    W, D, H = banker_box(s, strap="bold")
    badge(s, "check", W - 6, D + 6, H + 16, 10)
