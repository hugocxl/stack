from scenes.redraws.wearable_data_permission import wearable

DESCRIPTION = "A smartwatch on its banded strap shows a pulse trace on its screen and carries a circular sync badge at its lower corner."


def draw(s):
    wearable(s, "refresh")
