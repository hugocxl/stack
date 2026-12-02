from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, cylinder, rod, top, turned

DESCRIPTION = "A closed faucet on a basin deck holds a single droplet beneath its downward spout."


def draw(s):
    deck = top(s, -40, 40, 0)
    deck.plate([(0, 0), (150, 0), (150, 80), (0, 80)], 6)
    s.ellipse(56, 0, 0, 30, 22, DETAIL)
    s.ellipse(56, 0, 0, 4, 4, DETAIL)
    cylinder(s, -10, 0, 0, 12, 6)
    rod(s, (-10, 0, 6), (-10, 0, 70), 7)
    rod(s, (-10, 0, 62), (44, 0, 62), 5.5)
    rod(s, (44, 0, 62), (44, 0, 48), 5.5)
    rod(s, (-10, 0, 70), (-10, 0, 76), 9)
    rod(s, (-10, 0, 80), (-36, 0, 80), 3)
    rod(s, (-10, 0, 76), (-10, 0, 82), 5)
    turned(s, [(.01, 0), (3.6, 1.4), (5, 4.6), (3.6, 8.6), (1.4, 12), (.01, 14)], 44, 0, 24, BOLD)
