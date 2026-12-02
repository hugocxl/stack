from geometry import BOLD, DETAIL, EDGE

DESCRIPTION = "A platform ticket validator on a post has a rail ticket pushed into its stamping slot."


def ticket(s, w=84, d=47):
    # Matching notches in the long edges separate the stub from the ticket.
    notch = w - 19
    outline = [(3, 0), (notch - 4, 0), (notch - 3, 3), (notch, 4), (notch + 3, 3),
               (notch + 4, 0), (w - 3, 0), (w, 3), (w, d - 3),
               (w - 3, d), (notch + 4, d), (notch + 3, d - 3),
               (notch, d - 4), (notch - 3, d - 3), (notch - 4, d),
               (3, d), (0, d - 3), (0, 3)]
    s.face([(x, y, 0) for x, y in outline], DETAIL)
    s.face([(x, y, 2.5) for x, y in outline], EDGE)
    for x, y in ((w, 3), (w, d - 3), (0, d - 3)):
        s.line([(x, y, 0), (x, y, 2.5)], DETAIL)
    s.line([(notch, 6, 2.5), (notch, d - 6, 2.5)], DETAIL, dashed=True)


def bullet_train(s):
    z = 2.5
    s.line([(20, 30, z), (56, 30, z), (59, 28, z), (58, 25, z), (53, 20, z),
            (41, 15, z), (20, 15, z), (20, 30, z)], BOLD)
    s.line([(57, 24, z), (43, 24, z), (38, 19, z), (47, 19, z)], EDGE)
    for x in (24, 30):
        s.line([(x, 19, z), (x + 3, 19, z), (x + 3, 23, z), (x, 23, z), (x, 19, z)], DETAIL)


def draw(s):
    """A platform validator stamps the ticket pushed into its slot."""
    from scenes.redraws._s3 import fy, panel, rrect, seg
    from scenes.redraws._sf import left_face
    s.box(-8, -8, 0, 40, 40, 4, 2)
    s.box(4, 4, 4, 16, 16, 66, 2)
    s.box(-6, -6, 70, 36, 30, 38, 4)
    face = fy(-6, 24, 70)
    rrect(s, face, 6, 18, 24, 14, 2, EDGE)
    rrect(s, face, 8, 20, 20, 10, 1, DETAIL)
    for k in range(3):
        seg(s, face, (10 + k*6, 24), (13 + k*6, 24), BOLD)
    rrect(s, face, 5, 6, 26, 4, 1.5, EDGE)
    card = left_face(8, 24.5, 65)
    panel(s, card, 20, 13, .8, 1, BOLD)
    s.line([card(15, 2), card(15, 11)], DETAIL, dashed=True)
    s.line([card(3, 9), card(10, 9)], DETAIL)
    s.line([card(3, 5), card(8, 5)], DETAIL)
