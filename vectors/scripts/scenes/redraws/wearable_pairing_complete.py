from scenes.redraws.wearable_data_permission import wearable

DESCRIPTION = "A smartwatch on its banded strap shows a phone beside a wireless signal and carries a pairing check badge."


def draw(s):
    wearable(s, "check", "pair")
