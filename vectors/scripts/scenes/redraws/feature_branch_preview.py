from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, laptop, rrect, seg

DESCRIPTION = "An open laptop shows a main line with one feature branch splitting off and its preview window open."


def draw(s):
    screen = laptop(s)
    seg(s, screen, (6, 14), (90, 14), EDGE)
    for u in (12, 30, 70, 86):
        circle(s, screen, u, 14, 2.2, EDGE)
    s.line([screen(30, 14), screen(38, 26), screen(56, 26), screen(64, 14)], BOLD)
    for u in (44, 56):
        circle(s, screen, u, 26, 2.2, BOLD)
    rrect(s, screen, 34, 33, 34, 20, 1.5, EDGE)
    seg(s, screen, (34, 48), (68, 48))
    rrect(s, screen, 38, 36, 12, 9, .8, DETAIL)
    for v in (42, 38):
        seg(s, screen, (53, v), (64, v))
