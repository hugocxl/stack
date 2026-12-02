from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, rbox, seg, front

DESCRIPTION = "A row of folding lecture-hall seats has one seat folded down and open for a visitor to audit the class."


def draw(s):
    blk(s, -6, -6, 0, 104, 40, 3, 1)
    for k in range(4):
        x = k*24
        blk(s, x, 0, 3, 3, 26, 26, .8)
    for k in range(3):
        x = 3 + k*24
        rbox(s, (x, 0, 18), (21, 0, 0), (0, 3, 0), (0, -4, 34), EDGE)
        if k == 1:
            rbox(s, (x, 3, 18), (21, 0, 0), (0, 22, 0), (0, 0, 4), BOLD)
            seg(s, front(x, 25, 18), [(3, 2), (18, 2)], DETAIL)
        else:
            rbox(s, (x, 3, 14), (21, 0, 0), (0, 4, 0), (0, 0, 24), EDGE)
    for k in range(4):
        x = k*24
        blk(s, x - 1, 0, 26, 5, 26, 3, 1)
