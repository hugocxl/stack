from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, side

DESCRIPTION = "A continuous breakaway seal strip with perforated tear tabs straddles the seam between a lidded case and its base."


def draw(s):
    W, D = 140, 90
    s.box(0, 0, 0, W, D, 40, 4)
    s.box(-3, -3, 40, W + 6, D + 6, 22, 4)
    f = front(s, 0, D + 3.2, 0)
    seal = f.at(0, 0, 0).raised([(56, 26), (84, 26), (84, 58), (56, 58)], 1, BOLD)
    for v in (36, 48):
        seal.line([(56, v), (84, v)], DETAIL, dashed=True)
    seal.loop([(64, 50), (76, 50), (76, 56), (64, 56)], EDGE)
    seal.line([(66, 30), (74, 30)], DETAIL)
    f.line([(0, 40), (56, 40)], DETAIL)
    f.line([(84, 40), (W, 40)], DETAIL)
    for x in (12, W - 22):
        f.rect(x, 30, 10, 14, 1.5, EDGE)
