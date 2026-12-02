from scenes.redraws._s5 import *  # noqa: F401,F403
from geometry import DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._w2 import speech_bubble

DESCRIPTION = 'A phone on the desk shows a conversation whose newest raised message bubble carries a bold double check.'


def draw(s):
    sc, (w, h) = chat_phone(s)
    sc.rect(0, h - 12, w, 12, 0, DETAIL)
    sc.circle(8, h - 6, 3, DETAIL)
    sc.line([(14, h - 6), (30, h - 6)], DETAIL)
    b1 = sc.raised(bubble_outline(34, 14, left=True, tail=4), 1.2, EDGE)
    for f, x, y, ww in ((sc.at(4, 58), 0, 0, 34), (sc.at(w - 40, 76), 0, 0, 36)):
        pass
    sc.at(4, 72).raised(bubble_outline(32, 14, left=True, tail=4), 1.2).rules(6, 9, [18, 12], 4.5)
    sc.at(w - 40, 48).raised(bubble_outline(36, 14, left=False, tail=4), 1.2).rules(6, 9, [22, 14], 4.5)
    n = sc.at(8, 16).raised(bubble_outline(44, 20, left=False, tail=5), 2, BOLD)
    n.rules(6, 14, [28, 18], 5)
    tick(n, 28, 3, 5, BOLD, True)
    del b1


# Shared with other figures.
def message(s):
    def face(u, v):
        return .72*u, -.28*u - .19*v, v + 9

    speech_bubble(s, face, 75, 44, depth=6)
    for z, end, ink in ((31, 59, EDGE), (22, 50, DETAIL), (13, 39, DETAIL)):
        s.line([face(12, z), face(end, z)], ink)
    return face(76, 11)
