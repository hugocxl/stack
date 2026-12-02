from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A product box stands on a display shelf beside a dashed outline where a newer version would go, the shelf label unchanged.'


def draw(s):
    b = block(s, 0, 0, 0, 150, 50, 6)
    b.front.rect(60, 1.2, 30, 3.6, 1, DETAIL)
    c = block(s, 14, 10, 6, 46, 30, 64)
    c.front.rect(6, 34, 34, 22, 2, EDGE)
    c.front.line([(14, 40), (10, 45), (14, 50)], BOLD)
    c.front.line([(32, 40), (36, 45), (32, 50)], BOLD)
    c.front.rules(8, 24, [28, 18], 6)
    c.side.rules(6, 54, [16, 12], 5)
    d = front(s, 84, 40, 6)
    d.rect(0, 0, 46, 64, 1.5, BOLD, dashed=True)
    s.line([(84, 40, 70), (84, 10, 70), (130, 10, 70), (130, 40, 70)], GUIDE, dashed=True)
    s.line([(130, 10, 70), (130, 10, 6)], GUIDE, dashed=True)
