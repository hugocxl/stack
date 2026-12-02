from scenes.redraws._kit import warning
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, front, rod

DESCRIPTION = "Maintenance tickets with house marks hang on a spike board in a stack, and a warning triangle flags the top issue."


def draw(s):
    b = front(s, 0, 0, 0)
    b.plate([(0, 0), (140, 0), (140, 110), (0, 110)], 6)
    for i, (x, z, ink) in enumerate(((10, 54, EDGE), (74, 54, EDGE), (10, 8, EDGE), (74, 8, BOLD))):
        t = front(s, x, 2 + (6 if i == 3 else 0), z)
        t.plate([(0, 0), (56, 0), (56, 40), (0, 40)], 1, ink)
        t.loop([(6, 24), (16, 24), (16, 32), (11, 36), (6, 32)], ink)
        t.rules(22, 32, [26, 18], 6)
        t.rect(6, 6, 40, 8, 1.5, DETAIL)
        rod(s, (x + 28, 0, z + 36), (x + 28, 12, z + 36), 1.2)
    warning(s, 120, 20, 6, 30)
