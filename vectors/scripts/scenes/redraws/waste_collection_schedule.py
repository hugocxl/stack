from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, calendar, rod

DESCRIPTION = "A ring-bound desk calendar marks pickup day with a bold square, and a miniature wheeled bin stands in front of it."


def draw(s):
    page, cell = calendar(s, 0, 0, 0, 128, 92, 16, 5, 4)
    x, y, w, h = cell(3, 1)
    page.rect(x + 2, y + 2, w - 4, h - 4, 2, BOLD)
    for c, r in ((1, 0), (1, 2), (3, 3)):
        x, y, w, h = cell(c, r)
        page.circle(x + w/2, y + h/2, 2, DETAIL)
    bx, by = 96, 30
    s.solid([(bx, by), (bx + 24, by), (bx + 24, by + 24), (bx, by + 24)], 4, 34,
            top=[(bx - 2, by - 2), (bx + 26, by - 2), (bx + 26, by + 26), (bx - 2, by + 26)])
    s.box(bx - 3, by - 3, 38, 30, 30, 3, 1.5)
    rod(s, (bx + 25, by + 2, 4), (bx + 27, by + 2, 4), 4)
    rod(s, (bx + 25, by + 22, 4), (bx + 27, by + 22, 4), 4)
    for k in range(3):
        s.line([(bx + 24, by + 6 + k*6, 12), (bx + 24, by + 6 + k*6, 32)], DETAIL)
