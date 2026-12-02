from scenes.redraws._s1 import BOLD, DETAIL, EDGE, dotgrid, frame, front, lines, pushpin, slab, squircle

DESCRIPTION = "Index cards pinned to a corkboard are linked by string from one source card to the works that cite it."


def draw(s):
    board = front(0, 0, 0)
    inner = frame(s, board, 130, 90, 4)
    dotgrid(s, inner, 6, 6, 15, 10, 8, .4)
    cards = [((10, 52), EDGE), ((52, 22), BOLD), ((92, 54), EDGE), ((86, 10), EDGE), ((14, 10), EDGE)]
    pins = []
    for (u, v), ink in cards:
        at = front(4 + u, .6, 4 + v)
        slab(s, at, squircle(26, 18, 1), .5, ink)
        lines(s, at, 4, 10, (16, 12, 18), 3.2, ink if ink == BOLD else DETAIL)
        pins.append((4 + u + 13, 9.2, 4 + v + 15))
    src = pins[1]
    for p in pins:
        if p != src:
            s.line([src, p], EDGE)
    for p, ((u, v), ink) in zip(pins, cards):
        pushpin(s, p[0], 1.1, p[2], BOLD if ink == BOLD else EDGE, 2.6)
