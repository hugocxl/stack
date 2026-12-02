from scenes.redraws._s9 import BOLD, DETAIL, EDGE, clock, front, lean, rod

DESCRIPTION = "A stopwatch stands in front of a task clipboard whose elapsed-time row is boxed."


def draw(s):
    board = lean(s, 0, 0, 0, 16)
    board.plate([(0, 0), (80, 0), (80, 100), (0, 100)], 3)
    clip = board.key(26, 92, 28, 12, 3, 2)
    for i, v in enumerate((76, 60, 44, 28)):
        board.rect(8, v - 3, 6, 6, 1, DETAIL)
        board.line([(20, v), (64 if i % 2 else 56, v)], DETAIL)
    board.rect(18, 40, 52, 8, 1.5, BOLD)
    watch = front(s, 66, 44, 0)
    s.box(52, 30, 0, 30, 18, 3, 3)
    rod(s, (66, 34, 46), (66, 34, 52), 3)
    rod(s, (66, 34, 52), (66, 34, 55), 5)
    face = clock(watch, 0, 26, 21, 9, hour=2, minute=40)
