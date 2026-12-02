from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, rbox, top, tray

DESCRIPTION = "A seven-day pill organizer has one compartment lid flipped open over the day's capsules."


def draw(s):
    w, d, h = 15, 20, 10
    for i in range(7):
        x = i*(w + 1)
        if i == 3:
            rbox(s, (x, 0, h), (w, 0, 0), (0, -2, 0), (0, 3, 16), BOLD)
            def pills(s, floor, fw, fd, fh):
                for (u, v) in ((3, 5), (8, 11), (4, 13)):
                    px, py, pz = floor(u, v)
                    s.box(px, py, pz, 6, 3, 2.4, 1.2)
            tray(s, x, 0, 0, w, d, h, 1.4, pills)
        else:
            blk(s, x, 0, 0, w, d, h, 1.5)
            s.box(x - .3, -.3, h, w + .6, d + .6, 1.6, 1.5)
            for k in range(i + 1):
                circ(s, top(x, 0, h + 1.6), 3 + (k % 4)*3, 6 + (k//4)*4, .8, DETAIL, n=10)
