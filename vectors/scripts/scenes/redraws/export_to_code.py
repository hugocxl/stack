from scenes.redraws._s3 import BOLD, DETAIL, EDGE, oval, rounded

DESCRIPTION = "A model-kit sprue frame holds parts on its runners while one bracket part is lifted free above it."


def gate(s, a, b, z=0):
    s.tube([a + (z,), b + (z,)], 1.1, DETAIL)


def bracket(s, x, y, z, ink=EDGE):
    s.solid([(x, y), (x + 22, y), (x + 22, y + 6), (x + 6, y + 6), (x + 6, y + 18), (x, y + 18)], z, 4, ink=ink)
    s.line([(x + 3 + a, y + 3 + b, z + 4) for a, b in oval(0, 0, 1.4, 1.4, count=18)], DETAIL)


def draw(s):
    z = 2
    s.tube([(0, 0, z), (96, 0, z), (96, 70, z), (0, 70, z), (0, 0, z)], 1.8)
    s.tube([(48, 0, z), (48, 70, z)], 1.4)
    s.tube([(0, 35, z), (96, 35, z)], 1.4)
    # Parts hang from the runners on short gates.
    s.disk(24, 17, z - 1.5, 9, 9, 3.4)
    s.line([(24 + a, 17 + b, z + 1.9) for a, b in oval(0, 0, 3, 3, count=24)], DETAIL)
    gate(s, (24, 26), (24, 35), z)
    s.solid(rounded(60, 8, 26, 14, 3), z - 1.5, 3.4)
    gate(s, (73, 22), (73, 35), z)
    s.solid(rounded(10, 44, 30, 8, 4), z - 1.5, 3.4)
    gate(s, (25, 35), (25, 44), z)
    s.line([(64, 46, z + 1.9), (84, 46, z + 1.9), (84, 62, z + 1.9), (64, 62, z + 1.9), (64, 46, z + 1.9)], DETAIL, dashed=True)
    gate(s, (74, 35), (74, 46), z)
    s.line([(74, 54, z + 4), (74, 54, 26)], DETAIL, dashed=True)
    bracket(s, 63, 45, 30, BOLD)
