from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, bubble, front, profile

DESCRIPTION = "Three upright profile cards stand side by side in a slotted rail inside one thick speech-bubble frame."


def draw(s):
    b = front(s, 0, 0, 0)
    b.plate(bubble(160, 100, 14, .2), 10)
    s.box(10, -6, 14, 140, 10, 6, 2)
    for i in range(3):
        c = front(s, 16 + i*44, 2, 18)
        c.plate(__import__("geometry").rounded(0, 0, 38, 62, 4), 2, BOLD if i == 1 else EDGE)
        profile(c, 19, 40, 11, BOLD if i == 1 else EDGE)
        c.rules(8, 18, [22, 16], 6)
