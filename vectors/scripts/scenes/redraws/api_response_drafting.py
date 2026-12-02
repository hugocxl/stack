from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, laptop

DESCRIPTION = "An open laptop drafts an API response, its braced code block growing line by line toward a bold cursor."


def draw(s):
    lid = laptop(s)
    draw_on(s, lid, [(16, 52), (13, 52), (13, 30), (11, 28), (13, 26), (13, 14), (16, 14)], EDGE)
    for k, (indent, length) in enumerate(((22, 40), (30, 34), (30, 52), (30, 22), (22, 30))):
        draw_on(s, lid, [(indent, 48 - 7*k), (indent + length*.9, 48 - 7*k)], DETAIL if k != 2 else EDGE)
    draw_on(s, lid, [(56, 13), (59, 13)], BOLD)
    draw_on(s, lid, [(60, 11), (60, 17)], BOLD)
