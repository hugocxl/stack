from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, circle, drum_y, fz, keycap, oval, post, rrect, turned

DESCRIPTION = "A theatre spotlight on a yoke stand throws its beam onto a single knob on a mixing console."


def draw(s):
    # Spotlight behind the console, aimed toward +y.
    for foot in ((-20, -60, 0), (20, -60, 0), (0, -30, 0)):
        s.tube([(0, -48, 70), foot], 1.4)
    post(s, 0, -48, 70, 14, 2)
    s.tube([(-14, -48, 84), (-14, -48, 96), (14, -48, 96), (14, -48, 84)], 1.6)
    drum_y(s, -64, -36, 0, 96, 12)
    end = drum_y(s, -36, -32, 0, 96, 10, BOLD)
    circle(s, end, 0, 0, 7, DETAIL)
    # Console.
    W, D = 120, 60
    s.solid([(-W/2, 0), (W/2, 0), (W/2, D), (-W/2, D)], 0, 14, top=[(-W/2, 0), (W/2, 0), (W/2, D), (-W/2, D)])
    top = fz(-W/2, 0, 14)
    for i in range(10):
        if i in (4, 5):
            continue
        rrect(s, top, 8 + i*11, 6, 4, 36, 2, DETAIL)
        keycap(s, -W/2 + 7 + i*11, 10 + (i*13) % 24, 14, 6, 6, 2.4)
    for i in range(6):
        circle(s, top, 14 + i*18, D - 9, 3.4, DETAIL)
    s.line([(a, 26 + b, 14) for a, b in oval(0, 0, 18, 18, count=60)], GUIDE)
    for p in ((-10, -32, 102), (10, -32, 90)):
        s.line([p, (0, 26 - 18 if p[0] < 0 else 26 + 18, 14)], GUIDE)
    turned(s, [(7, 0), (7, 5), (5, 8), (.1, 8.5)], 0, 26, 14, ink=BOLD)
