from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, desk_mic, top

DESCRIPTION = "A desk broadcast microphone stands at the head of a transcript lying flat, its first utterance tagged bold and a second block of dialogue below."


def draw(s):
    p = top(s, 0, 120, 0)
    p.plate([(0, 0), (96, 0), (96, 120), (0, 120)], 1.2)
    p.rect(6, 96, 22, 12, 2, BOLD)
    p.circle(12, 102, 2.6, BOLD)
    p.rules(34, 106, [52, 44, 50], 7, EDGE)
    p.rect(6, 58, 22, 12, 2, DETAIL)
    p.rules(34, 68, [52, 40, 48, 30], 7, DETAIL)
    p.rules(6, 26, [80, 70], 7, GUIDE)
    desk_mic(s, -30, -20, 0)
