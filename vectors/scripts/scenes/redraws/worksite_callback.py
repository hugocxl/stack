from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod, turned

DESCRIPTION = "A hard hat rests in front of a desk phone whose handset sits on its cradle, with a return-call badge."


def draw(s):
    s.box(0, 0, 0, 90, 60, 22, 6)
    s.solid(__import__("geometry").rounded(0, 0, 90, 34, 6), 22, 10, top=__import__("geometry").rounded(0, 4, 90, 26, 6))
    key = __import__("scenes.redraws._s9", fromlist=["top"]).top(s, 0, 60, 22)
    for j in range(3):
        for i in range(3):
            key.key(52 + i*11, 6 + j*8, 8, 5, 1.4, 1.2)
    key.rect(10, 6, 30, 18, 2, DETAIL)
    rod(s, (6, 16, 36), (84, 16, 36), 6)
    rod(s, (2, 16, 36), (12, 16, 36), 8, BOLD)
    rod(s, (78, 16, 36), (88, 16, 36), 8, BOLD)
    s.ellipse(28, 104, 0, 46, 34, EDGE)
    turned(s, [(.01, 0), (34, 0), (34, 4), (30, 6), (30, 22), (24, 34), (12, 40), (.01, 41)], 28, 104, 0, EDGE)
    s.line([(28 + 30*.0, 104 + 30, 6), (28, 104 + 12, 40)], DETAIL)
    s.ellipse(28, 104, 6, 30, 30, DETAIL, -45, 135)
    badge(s, "back", 98, 66, 52, 12)
