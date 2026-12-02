from scenes.redraws._kit import arrow
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, cylinder, top

DESCRIPTION = "A sealed payment envelope with a storefront stamp lies beside a stack of coins, a bold arrow sending it outward."


def draw(s):
    env = top(s, 0, 70, 0)
    env.plate([(0, 0), (110, 0), (110, 70), (0, 70)], 3)
    env.line([(0, 70), (55, 32), (110, 70)], EDGE)
    env.line([(0, 0), (42, 40)], DETAIL)
    env.line([(110, 0), (68, 40)], DETAIL)
    env.rect(86, 48, 18, 16, 1.5, EDGE)
    env.line([(88, 58), (102, 58), (100, 62), (90, 62), (88, 58)], DETAIL)
    env.line([(90, 50), (90, 58)], DETAIL)
    env.line([(100, 50), (100, 58)], DETAIL)
    env.circle(55, 32, 5, BOLD)
    for k in range(5):
        cylinder(s, -26, 40, k*4.4, 14, 4.4, EDGE)
    arrow(s, [(118, 36, 0), (160, 36, 0)], BOLD, 8)
