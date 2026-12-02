from scenes.redraws.token_renewal import token

DESCRIPTION = "A thick hardware security token shows a masked passcode in its display above a round button, with a key ring and a clock badge."


def draw(s):
    token(s, "clock")
