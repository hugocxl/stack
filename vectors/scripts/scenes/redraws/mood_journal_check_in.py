from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An open mood journal records a check-in with a heart in a thought bubble and a rating slider, a pen resting across it.'


def draw(s):
    l, r = open_book(s, 0, 0, 0, 62, 84)
    l.rect(6, 66, 22, 12, 1.5, DETAIL)
    l.rules(6, 54, [50, 44, 50, 36, 46, 30], 7)
    r.loop(bubble_outline(44, 30, left=True, tail=6), EDGE) if False else None
    b = r.at(8, 42)
    b.loop(bubble_outline(44, 30, left=True, tail=6), EDGE)
    b.glyph("heart", 22, 15, 9, BOLD)
    r.line([(8, 22), (54, 22)], DETAIL)
    for k in range(5):
        r.line([(8 + k*11.5, 20), (8 + k*11.5, 24)], DETAIL)
    r.circle(42.5, 22, 3.4, BOLD)
    s.tube([(30, 100, 9), (70, 64, 12)], 2.2)
