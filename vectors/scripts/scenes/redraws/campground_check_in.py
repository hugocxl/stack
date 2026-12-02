from scenes.redraws._s1 import badge, tent

DESCRIPTION = "A ridge tent stands pitched on its ground sheet with guy ropes staked out, its door flap open, under an inward arrow badge."


def draw(s):
    tent(s)
    badge(s, "back", 96, 70, 40, 10)
