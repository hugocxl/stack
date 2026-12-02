from scenes.redraws._s0 import BOLD, EDGE, circle, ring_plate, turned, xy

DESCRIPTION = "Two thick hoops overlap on the floor, game pawns standing in each and one bold pawn in the space they share."


def pawn(s, x, y, ink=EDGE, k=1.0):
    turned(s, [(7*k, 0), (7*k, 2*k), (4*k, 4*k), (2.6*k, 12*k), (4.4*k, 13.5*k), (2.4*k, 15*k)], x, y, 4, ink, steps=3)
    from scenes.redraws._s0 import sphere
    sphere(s, x, y, 4 + 20*k, 5*k, ink)


def draw(s):
    ring_plate(s, xy(0, 0, 4), circle(0, 0, 50, n=96), circle(0, 0, 42, n=96), 4)
    ring_plate(s, xy(0, 0, 4), circle(60, 30, 50, n=96), circle(60, 30, 42, n=96), 4)
    for x, y in ((-20, -10), (-6, -28), (-24, 16), (80, 30), (66, 56), (90, 10)):
        pawn(s, x, y)
    pawn(s, 30, 14, BOLD, 1.3)
