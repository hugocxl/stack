from scenes.redraws._kit import badge
from scenes.redraws.attachment_delivered import attachment

DESCRIPTION = "A wire paperclip holds a small photo to a document leaning in a desk stand, an X badge at its lower corner."


def draw(s):
    badge(s, "x", *attachment(s), 11)
