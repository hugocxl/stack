from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, hourglass, laptop, rrect

DESCRIPTION = "An open laptop shows a password field and sign-in button while an hourglass stands beside it."


def draw(s):
    hourglass(s, 128, 10, 0, 42, 11)
    screen = laptop(s)
    rrect(s, screen, 26, 30, 44, 9, 2, EDGE)
    for k in range(6):
        circle(s, screen, 32 + k*5, 34.5, 1.1, BOLD)
    rrect(s, screen, 34, 15, 28, 8, 3, DETAIL)
    circle(s, screen, 48, 50, 4, DETAIL)
