from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, lean

DESCRIPTION = "On a mixing console, six channel faders are slid to the same bold target level across their slots."


def draw(s):
    s.box(0, -50, 0, 150, 60, 12, 4)
    deck = lean(s, 0, 10, 12, 62)
    deck.plate([(0, 0), (150, 0), (150, 70), (0, 70)], 4)
    level = 34
    for i in range(6):
        x = 16 + i*23
        deck.rect(x - 1.5, 8, 3, 54, 1.5, DETAIL)
        for k in range(0, 9):
            deck.line([(x + 5, 10 + k*6), (x + 8, 10 + k*6)], GUIDE)
        deck.key(x - 6, level - 4, 12, 8, 3, 1.5)
    deck.line([(4, level), (146, level)], BOLD, dashed=True)
    for i in range(6):
        deck.circle(16 + i*23, 2, 1.2, DETAIL)
