from scenes.redraws._s8 import BOLD, DETAIL, EDGE, globe, turned

DESCRIPTION = "A desk globe on its curved stand shows its latitude and meridian lines, with a bold pushpin stuck into its grid."


def draw(s):
    c = globe(s, 0, 0, 0, 36)
    turned(s, [(.01, 0), (1, 6), (1, 12), (6, 13), (6, 16), (3.4, 18), (3.4, 26), (6, 28), (.01, 29)], 10, 22, c + 20, BOLD)
