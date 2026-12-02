from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A box truck stands with its rear door rolled up, the shipped carton riding out on its tail-lift platform.'


def draw(s):
    cab = block(s, -40, 6, 10, 40, 48, 46)
    cab.front.rect(18, 22, 18, 18, 1.5, DETAIL)
    cab.front.circle(14, 20, 1, DETAIL)
    s.face([(-40, 6, 40), (-28, 6, 56), (-28, 54, 56), (-40, 54, 40)])
    body = block(s, 0, 0, 10, 110, 60, 66)
    body.front.rect(4, 4, 102, 58, 1, DETAIL)
    sd = body.side
    sd.face([(4, 4), (56, 4), (56, 60), (4, 60)])
    sd.line([(5.5, 5.5), (5.5, 58.5), (54.5, 58.5)], GUIDE)
    for k in range(4):
        sd.line([(4, 52 + k*2.4), (56, 52 + k*2.4)], DETAIL)
    block(s, 110, 4, 8, 34, 52, 3)
    c = block(s, 116, 12, 11, 24, 30, 22, BOLD)
    c.top.line([(12, 0), (12, 30)], DETAIL)
    c.front.rect(3, 6, 10, 7, 1, DETAIL)
    c.side.line([(15, 0), (15, 22)], DETAIL)
    for x in (-24, 20, 88):
        w = front(s, x, 60, 10)
        w.plate(circ(0, 0, 10), 6)
        w.circle(0, 0, 4, DETAIL)
