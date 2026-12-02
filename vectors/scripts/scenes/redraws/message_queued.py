from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A phone on the desk shows a conversation whose newest message waits in a dashed bubble with a clock mark.'


def draw(s):
    sc, (w, h) = chat_phone(s)
    sc.rect(0, h - 12, w, 12, 0, DETAIL)
    sc.circle(8, h - 6, 3, DETAIL)
    sc.line([(14, h - 6), (30, h - 6)], DETAIL)
    sc.at(4, 72).raised(bubble_outline(32, 14, left=True, tail=4), 1.2).rules(6, 9, [18, 12], 4.5)
    sc.at(w - 40, 48).raised(bubble_outline(36, 14, left=False, tail=4), 1.2).rules(6, 9, [22, 14], 4.5)
    n = sc.at(8, 16)
    n.loop(bubble_outline(44, 20, left=False, tail=5), BOLD, dashed=True)
    n.rules(6, 14, [22, 14], 5)
    clock_face(n, 33, 7, 4, BOLD, BOLD)
