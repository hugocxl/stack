from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A member pass with a portrait rises out of an open envelope under an outbound arrow badge.'


def draw(s):
    def insert(f, w, h):
        c = f.at(16, 22)
        c.plate(rr(w - 32, 56, 4), 1.2, BOLD)
        c.rect(6, 22, 20, 26, 2.5, DETAIL)
        avatar(c, 16, 28, 16, EDGE)
        c.rules(32, 44, [36, 24, 30], 6)
    envelope(s, 0, 0, 0, 116, 70, insert=insert)
    badge(s, "arrow", 104, 10, 84, 12)
