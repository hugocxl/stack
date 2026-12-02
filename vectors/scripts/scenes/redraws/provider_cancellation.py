from scenes.redraws._kit import badge
from scenes.redraws.provider_profile import provider_face

DESCRIPTION = "A desk card holder displays a provider's business card, with an X badge for the cancelled booking."


def draw(s):
    provider_face(s)
    badge(s, "x", 104, 30, 22, 13)
