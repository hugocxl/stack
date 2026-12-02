from scenes.redraws._s3 import BOLD, EDGE, funnel_stand, turned

DESCRIPTION = "A mesh sieve in a funnel on a lab stand holds back larger pebbles while the fine part fills the beaker below."


def draw(s):
    x, y, z = funnel_stand(s, fill=12, sieve=True)
    for dx, dy, r, ink in ((-8, 2, 4, EDGE), (6, -6, 3.4, EDGE), (4, 8, 4.4, BOLD), (-4, -10, 3, EDGE)):
        turned(s, [(.1, 0), (r, r*.6), (r*.9, r*1.4), (.1, r*1.8)], x + dx, y + dy, z - 1, ink=ink, steps=3)
