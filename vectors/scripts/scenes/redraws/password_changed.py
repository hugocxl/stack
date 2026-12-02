from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A combination padlock has its four number wheels freshly reset, its shackle closed and a check badge beside it.'


def draw(s):
    from scenes.redraws._sf import padlock
    body = padlock(s, 0, 0, 0, 70, 54, 22, keyhole=False)
    for i in range(4):
        x = 10 + i*14
        w = body
        s.face([w(x, 12), w(x + 11, 12), w(x + 11, 34), w(x, 34)], EDGE)
        for k in range(5):
            s.line([w(x + 1, 15 + k*4.4), w(x + 10, 15 + k*4.4)], DETAIL if k != 2 else BOLD)
    s.line([body(6, 23), body(64, 23)], GUIDE)
    badge(s, "check", 76, 4, 14, 11)
