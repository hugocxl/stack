from scenes.redraws._s1 import BOLD, DETAIL, crt_terminal, seg

DESCRIPTION = "A boxy terminal with a deep body and its own keyboard shows a prompt chevron and a short typed command."


def draw(s):
    scr = crt_terminal(s)
    seg(s, scr, [(6, 34), (11, 30), (6, 26)], BOLD)
    seg(s, scr, [(15, 26), (34, 26)], BOLD)
    seg(s, scr, [(38, 26), (38, 32)], BOLD)
    for k, w in enumerate((40, 30, 46)):
        seg(s, scr, [(6, 18 - k*5), (6 + w, 18 - k*5)], DETAIL)
