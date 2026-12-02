from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, bubble, front, rod, side, top

DESCRIPTION = "An open doorway has a welcome mat at its threshold and a speech-bubble sign hanging from a hook on the open door."


def draw(s):
    fr = front(s, 0, 0, 0)
    fr.plate([(-8, 0), (0, 0), (0, 110), (60, 110), (60, 0), (68, 0), (68, 118), (-8, 118)], 10)
    door = side(s, 60, 0, 0)
    door = type(door)(s, (60, 0, 0), (0, 1, 0), (0, 0, 1))
    door.plate([(0, 0), (54, 0), (54, 108), (0, 108)], 3)
    door.circle(46, 54, 2, EDGE)
    door.rect(8, 64, 38, 34, 2, DETAIL)
    door.rect(8, 10, 38, 44, 2, DETAIL)
    rod(s, (60, 27, 92), (64, 27, 92), 1)
    sign = front(s, 30, 34, 66) if False else None
    hang = type(door)(s, (64, 10, 60), (0, 1, 0), (0, 0, 1))
    hang.plate([(q[0], q[1]) for q in bubble(34, 22, 5, .3)], 2, BOLD)
    hang.rules(6, 15, [22, 16], 5)
    hang.line([(10, 22), (17, 32), (24, 22)], DETAIL)
    mat = top(s, 4, 40, 0)
    mat.plate([(0, 0), (52, 0), (52, 30), (0, 30)], 1.6)
    mat.rect(4, 4, 44, 22, 2, DETAIL)
