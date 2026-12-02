from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, cylinder, top

DESCRIPTION = "A torn trip receipt lies flat with a rail pictogram, two itemized fare rows and a separated total, two coins stacked beside it."


def draw(s):
    r = top(s, 0, 120, 0)
    teeth = [(64 - 4*k, 120 + (3 if k % 2 else 0)) for k in range(17)]
    r.plate([(0, 0), (64, 0)] + teeth + [(0, 120)], 1)
    r.rect(20, 92, 24, 18, 4, EDGE)
    r.rect(24, 102, 16, 5, 1, DETAIL)
    r.circle(26, 95, 1.6, DETAIL)
    r.circle(38, 95, 1.6, DETAIL)
    r.line([(18, 88), (46, 88)], DETAIL)
    for v in (74, 64):
        r.line([(8, v), (36, v)], DETAIL)
        r.line([(46, v), (56, v)], DETAIL)
    r.line([(8, 52), (56, 52)], GUIDE, dashed=True)
    r.rect(6, 34, 52, 12, 1.5, BOLD)
    r.rules(8, 22, [40, 30], 5, GUIDE)
    for k in range(2):
        cylinder(s, 96, 60, k*4, 15, 4)
    s.ellipse(96, 60, 8, 10, 10, DETAIL)
