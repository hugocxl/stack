from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, lens, loop, monitor, portrait, rounded

DESCRIPTION = "A magnifier held before a desktop display enlarges the row of command buttons under an action summary."


def draw(s):
    face = monitor(s)
    portrait(s, face, 18, 50, 7)
    draw_on(s, face, [(32, 56), (70, 56)], EDGE)
    for k, length in enumerate((60, 48, 66)):
        draw_on(s, face, [(32, 49 - 6*k), (32 + length*.9, 49 - 6*k)], DETAIL)
    for u, w in ((10, 26), (40, 26), (70, 30)):
        draw_on(s, face, loop(rounded(u, 12, w, 9, 3)), BOLD if u == 70 else EDGE)
    lens(s, 80, 24, 34, 17, (1, -1.2))
