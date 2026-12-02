from scenes.redraws._s6 import badge, binder

DESCRIPTION = "A policy binder with labelled index tabs stands beside a check badge for the passed checkpoint."


def draw(s):
    c = binder(s, 0, 0, 0, tabs=(0, 1, 2), bold_tab=1)
    c.box(10, 46, 36, 18, 1.5)
    c.rows(14, 58, (26, 18), 5)
    c.rows(10, 30, (36, 30, 34), 5)
    badge(s, "check", 80, 40, 16, 13)
