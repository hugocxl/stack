from scenes.redraws._s1 import BOLD, DETAIL, EDGE, cyl, lectern, rr, seal, seg

DESCRIPTION = "A public-hearing lectern with a civic seal on its front holds a gooseneck microphone bent toward the speaker."


def draw(s):
    fr = lectern(s, 0, 0, 50, 34, 58)
    seal(s, fr, 25, 24, 8, EDGE, ribbons=False)
    cyl(s, 34, 12, 64, 4, 2)
    s.tube([(34, 12, 66), (34, 12, 84), (34, 8, 92), (34, 2, 95)], 1.3, BOLD)
    s.tube([(34, 2, 95), (34, -6, 95)], 2.8, BOLD)
    s.face([(10, 26, 61.5), (30, 26, 61.5), (30, 6, 67.5), (10, 6, 67.5)], DETAIL)
    for k in range(3):
        s.line([(13, 22 - k*5, 62.7 + k*1.5), (27, 22 - k*5, 62.7 + k*1.5)], DETAIL)
