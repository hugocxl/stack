from scenes.redraws._s0 import BOLD, EDGE, letter, vial, xz

DESCRIPTION = "Two test platforms marked A and B each hold a rack of sample vials, one vial in B standing out."


def draw(s):
    for x0, name in ((0, "A"), (68, "B")):
        s.box(x0, 0, 0, 52, 40, 12, 4)
        face = xz(x0, 40, 0)
        letter(s, face, name, 26, 2.5, 7, BOLD)
        for j in range(2):
            for i in range(3):
                focal = name == "B" and (i, j) == (2, 1)
                vial(s, x0 + 12 + i*14, 10 + j*16, 12, 22 if focal else 16, ink=BOLD if focal else EDGE)
