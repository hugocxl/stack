from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A phone on the desk shows a comment thread, the newest raised comment bubble ringing a small bell beside its three lines.'


def draw(s):
    sc, (w, h) = chat_phone(s)
    sc.rect(0, h - 12, w, 12, 0, DETAIL)
    sc.line([(6, h - 6), (30, h - 6)], DETAIL)
    for i in range(2):
        g = sc.at(4, 70 - i*24)
        g.raised(bubble_outline(44, 18, left=True, tail=4), 1.2).rules(6, 12, [28, 18], 5)
    n = sc.at(4, 16).raised(bubble_outline(w - 8, 26, left=True, tail=5), 2.4, BOLD)
    n.rules(6, 20, [28, 22, 14], 5)
    bl = n.at(40, 6)
    bl.line([(-5, 0), (5, 0)], BOLD)
    bl.line([(-4, 0), (-4, 6), (-2, 10), (0, 11), (2, 10), (4, 6), (4, 0)], BOLD)
    bl.circle(0, -1.6, 1, BOLD)
