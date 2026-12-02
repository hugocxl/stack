from scenes.redraws._s1 import badge, tent

DESCRIPTION = "A ridge tent stands pitched on its ground sheet with guy ropes staked out, its door flap open, under a check badge."


def draw(s):
    tent(s)
    badge(s, "check", 96, 70, 40, 10)
