from scenes.redraws._s3 import BOLD, DETAIL, EDGE, oval, turned

DESCRIPTION = "A tower of nested sieves, each mesh finer than the one above, sorts grains down to a collecting pan."


def sieve(s, z, r, h, step, ink=EDGE):
    turned(s, [(r, 0), (r, h), (r + 1.5, h + 1)], 0, 0, z, ink=ink, steps=2)
    k = -r + step
    while k < r:
        w = (r*r - k*k)**.5 - 2
        s.line([(k, -w, z + h + 1), (k, w, z + h + 1)], DETAIL)
        s.line([(-w, k, z + h + 1), (w, k, z + h + 1)], DETAIL)
        k += step


def draw(s):
    turned(s, [(.1, 0), (40, 0), (40, 10), (41.5, 11)], 0, 0, 0)
    sieve(s, 11, 40, 14, 16)
    sieve(s, 26, 40, 14, 11, BOLD)
    sieve(s, 41, 40, 14, 7)
    s.line([(a, b, 56) for a, b in oval(0, 0, 38, 38, count=90)], DETAIL)
    for x, y in ((-8, 4), (6, -10), (12, 8), (-14, -6)):
        turned(s, [(.1, 0), (4, 2.5), (.1, 5)], x, y, 56, steps=3)
