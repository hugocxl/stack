from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A membership credential with a portrait and an embossed seal stands in a desk holder under a refresh badge.'


def draw(s):
    f = card_stand(s, 0, 0, 0, 100, 64)
    avatar(f, 22, 28, 24, EDGE)
    f.rect(8, 10, 28, 36, 3, DETAIL)
    f.rules(44, 44, [40, 28, 34], 6)
    f.circle(78, 16, 9, DETAIL)
    star(f, 78, 16, 5, EDGE)
    badge(s, "refresh", 96, 6, 72, 12)
