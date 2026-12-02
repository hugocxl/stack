from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A desktop voice recorder shows a saved waveform in its window beside a microphone grille, its round record key raised and ready.'


def draw(s):
    b = slab(s, 0, 0, 0, 120, 66, 14, 7)
    b.front.slots(14, 4, 14, 6, 3.4)
    t = b.top
    t.well(8, 30, 64, 28, 2.5)
    bars(t, 14, 44, [3, 6, 11, 8, 15, 19, 12, 7, 14, 18, 10, 5, 9, 13, 6, 3], 1.4, 2.2)
    t.line([(46, 33), (46, 55)], EDGE)
    t.dots(84, 36, 6, 6, 4.4, .9)
    for i in range(3):
        t.key(8 + i*15, 8, 11, 11, 1.8, 2.4)
    t.glyph("pause", 13.5, 13.5, 3.2, DETAIL)
    t.glyph("play", 28.5, 13.5, 3.2, DETAIL)
    t.glyph("back", 43.5, 13.5, 3.2, DETAIL)
    rb = t.raised(circ(95, 15, 8), 3, BOLD)
    rb.circle(95, 15, 4, BOLD)
