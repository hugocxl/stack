from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A desk service bell rests quietly on its round base with the plunger raised, nothing ringing.'


def draw(s):
    service_bell(s)
    s.ellipse(0, 0, 47, 10, 10, GUIDE) if False else None
