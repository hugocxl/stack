from scenes.redraws._s1 import DETAIL, EDGE, badge, blk, chair, leg, turned

DESCRIPTION = "A conference table set with six chairs and a speakerphone carries an X badge for a cancelled meeting."


def draw(s):
    for x in (12, 40, 68):
        chair(s, x, -12, "+y")
    chair(s, -14, 22, "+x")
    for x, y in ((4, 4), (86, 4), (4, 40), (86, 40)):
        leg(s, x, y, 0, 24, 1.6)
    blk(s, 0, 0, 24, 90, 44, 3, 4)
    turned(s, [(8, 0), (8, 1.5), (5, 3.5), (1.5, 4.5), (0.2, 4.6)], 45, 22, 27)
    s.ellipse(45, 22, 28.5, 5.5, 5.5, DETAIL)
    for x in (12, 40, 68):
        chair(s, x, 56, "-y")
    badge(s, "x", 90, 46, 44, 11)
