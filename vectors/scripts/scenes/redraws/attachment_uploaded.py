from scenes.redraws._kit import badge
from scenes.redraws.attachment_delivered import attachment

DESCRIPTION = "A wire paperclip holds a small photo to a document leaning in a desk stand, an upward arrow badge at its lower corner."


def draw(s):
    badge(s, "up", *attachment(s), 11)
