from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, plane, sphere, tube, turned

DESCRIPTION = "A reporter's microphone on a desk stand rises from one covered block of a folded street map."

PANEL = 34
RISE = 10


def panel(k):
    """Accordion panels alternate up and down about lines parallel to y."""
    x0 = k*PANEL
    z0 = 0 if k % 2 == 0 else RISE
    dz = RISE if k % 2 == 0 else -RISE
    run = (PANEL*PANEL - dz*dz) ** .5
    n = (run*run + dz*dz) ** .5
    return plane((x0, 0, z0), (run/n, 0, dz/n), (0, 1, 0)), run


def draw(s):
    for k in range(4):
        face, run = panel(k)
        s.face([face(0, 0), face(PANEL, 0), face(PANEL, 90), face(0, 90)], EDGE)
        for v in (22, 48, 70):
            draw_on(s, face, [(1, v), (PANEL - 1, v)], DETAIL)
        draw_on(s, face, [(PANEL*.55, 1), (PANEL*.55, 89)], DETAIL)
    face, _ = panel(2)
    draw_on(s, face, [(4, 52), (16, 52), (16, 66), (4, 66), (4, 52)], BOLD)
    base = face(10, 59)
    x, y, z = base
    turned(s, [(9, 0), (9, 3), (3, 4)], x, y, z, steps=1)
    tube(s, [(x, y, z + 3), (x, y, z + 50)], 1.4)
    s.box(x - 7, y - 7, z + 34, 14, 14, 11, 2)
    turned(s, [(3, 48), (4.5, 60)], x, y, z, steps=1)
    sphere(s, x, y, z + 68, 9, BOLD)
