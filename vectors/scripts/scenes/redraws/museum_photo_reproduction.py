from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "A copy stand's camera looks straight down at a ring sculpture print laid on its baseboard between two lamps."


def draw(s):
    b = slab(s, 0, 0, 0, 120, 96, 5, 3)
    p = b.top.at(26, 20, 0)
    pr = p.raised(rr(64, 54, 1), .8)
    pr.rect(5, 5, 54, 44, 1, DETAIL)
    pr.circle(32, 30, 10, BOLD)
    pr.circle(32, 30, 6.4, BOLD)
    pr.rect(22, 9, 20, 9, 0, EDGE)
    block(s, 52, 4, 5, 14, 12, 104)
    b.top.rect(48, 80, 22, 16, 1, GUIDE)
    arm = block(s, 46, 16, 84, 26, 30, 10)
    cam = block(s, 44, 32, 66, 30, 22, 18, EDGE)
    cam.front.circle(8, 9, 3, DETAIL)
    cam.front.rect(18, 12, 8, 4, 1, DETAIL)
    s.disk(59, 43, 56, 9, 9, 10)
    s.ellipse(59, 43, 56, 6, 6, DETAIL)
    for x in (8, 112):
        post(s, x, 10, 5, 60, 1.4)
        s.disk(x, 10, 62, 8, 8, 8)
