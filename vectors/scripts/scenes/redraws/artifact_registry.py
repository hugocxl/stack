from scenes.redraws._s0 import drawer_cabinet, turned

DESCRIPTION = "A museum registry card cabinet has one drawer pulled out to show its index cards, one card raised, a small vase on top."


def draw(s):
    W, H, _ = drawer_cabinet(s, cols=2, rows=4, pulled=(1, 2))
    turned(s, [(.1, 0), (6, 0), (9, 8), (8, 16), (4, 20), (3.5, 25), (5, 27)], 22, 30, H + 6, steps=4)
