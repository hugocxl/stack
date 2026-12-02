from scenes.redraws._s4 import *

DESCRIPTION = "A door section has a new keypad mounted above its old keyed deadbolt cylinder."


def deadbolt(s, *, inserted):
    """The same door section and deadbolt, with or without a key in the cylinder."""
    return deadbolt_door(s, inserted=inserted)


def draw(s):
    deadbolt_door(s, inserted=False, keypad=True)
