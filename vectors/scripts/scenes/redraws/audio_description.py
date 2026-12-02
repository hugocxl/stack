from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, ring_plate, rounded, slab, tube, xz

DESCRIPTION = "A narration tape spool turns on its own spindle in parallel with a separate strip of video film frames."


def draw(s):
    s.box(0, -10, 0, 150, 40, 5, 4)
    for x in (32, 112):
        tube(s, [(x, 0, 5), (x, 0, 34)], 2)
    film = slab(s, xz(12, 4, 40), rounded(0, 0, 126, 34, 1), 1.4)
    for k in range(21):
        draw_on(s, film, loop(rounded(3 + 6*k, 2, 3, 3, .6)), DETAIL)
        draw_on(s, film, loop(rounded(3 + 6*k, 29, 3, 3, .6)), DETAIL)
    for k in range(4):
        draw_on(s, film, loop(rounded(4 + 31*k, 8, 27, 18, 1.5)), EDGE)
        draw_on(s, film, [(8 + 31*k, 11), (16 + 31*k, 20), (22 + 31*k, 14), (28 + 31*k, 11)], DETAIL)
    tube(s, [(50, 14, 5), (50, 14, 16)], 2)
    s.disk(50, 14, 5, 20, 20, 3)
    s.disk(50, 14, 8, 14, 14, 9, BOLD)
    s.disk(50, 14, 17, 20, 20, 2)
    s.ellipse(50, 14, 19, 4, 4, EDGE)
    s.line([(64, 28, 12), (130, 28, 12)], BOLD)
    s.box(124, 20, 5, 16, 16, 12, 3)
