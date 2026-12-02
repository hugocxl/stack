from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A padlock with a key turned in its keyhole carries a refresh badge at its lower right.'


def draw(s):
    from scenes.redraws._sf import padlock
    body = padlock(s, 0, 0, 0, 64, 52, 20)
    k = front(s, 32, 2, 26)
    k.plate(circ(0, 0, 3), 1)
    s.tube([(32, 2, 26), (32, 14, 26)], 1.4)
    kh = side(s, 32, 26, 26) if False else None
    bow = F(s, (32, 14, 26), (0, 1, 0), (0, 0, 1))
    bow.plate(circ(8, 0, 8), 2, BOLD)
    bow.circle(8, 0, 3, BOLD)
    badge(s, "refresh", 64, 8, 6, 11)
