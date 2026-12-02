from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, cyl, rr, seg, top

DESCRIPTION = "An editing console's jog wheel sits below a timeline screen where one caption cue starts on the bold playhead."


def draw(s):
    blk(s, 0, 0, 0, 104, 70, 9, 3)
    deck = top(0, 0, 9)
    rr(s, deck, 6, 5, 92, 28, 2, EDGE)
    wave = [(10 + k*2, 13 + (3.5 if k % 2 else -3.5)*(.4 + .6*abs(((k*7) % 11) - 5)/5)) for k in range(41)]
    seg(s, deck, wave, DETAIL)
    for u, w, ink in ((10, 18, DETAIL), (46, 24, BOLD), (76, 16, DETAIL)):
        rr(s, deck, u, 22, w, 6, 1.2, ink)
    seg(s, deck, [(46, 7), (46, 31)], BOLD)
    for j in range(2):
        for i in range(3):
            rr(s, deck, 8 + i*11, 42 + j*11, 8, 7, 1.5, EDGE)
    cyl(s, 72, 52, 9, 15, 4)
    s.ellipse(72, 52, 13, 11, 11, DETAIL)
    cyl(s, 79, 48, 13, 2.4, 1.5)
