from scenes.redraws._s1 import BOLD, DETAIL, EDGE, front, loupe, monitor, rr, seg

DESCRIPTION = "A monitor plays a video above a strip of caption cues, with a magnifier held over the cue under review."


def draw(s):
    scr = monitor(s, 0, 0, 112, 72)
    seg(s, scr, [(0, 30), (22, 46), (36, 36), (56, 54), (78, 34), (100, 44)], DETAIL)
    rr(s, scr, 0, 2, 100, 16, 1.5, EDGE)
    for u, w, ink in ((4, 18, DETAIL), (26, 26, BOLD), (56, 16, DETAIL), (76, 20, DETAIL)):
        rr(s, scr, u, 6, w, 8, 1.2, ink)
    seg(s, scr, [(30, 10), (48, 10)], BOLD)
    loupe(s, front(0, 14, 28), 45, 10, 15, EDGE, handle=(1, -1))
