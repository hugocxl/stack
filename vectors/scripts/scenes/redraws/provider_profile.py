from geometry import EDGE
from scenes.redraws._w4 import bezier_path, standing_card

def portrait(face, u, v, scale=1, ink=EDGE):
    """Print a featureless head-and-shoulders symbol inside a credential."""
    face.oval(u, v + 8*scale, 7.2*scale, 7.2*scale, ink)
    shoulders = bezier_path(
        (-14, -9),
        ((-12, 1), (12, 1), (14, -9)),
        ((9, -13), (-9, -13), (-14, -9)),
    )
    face.outline([(u + a*scale, v + b*scale) for a, b in shoulders[:-1]], ink)


def provider_card(s):
    """A rigid landscape credential with its integral lanyard opening."""
    card = standing_card(s, 101, 66, angle=-28, lean=.40, depth=6)
    card.frame(40, 55, 21, 5.5, 2.65, EDGE)
    return card


# Redrawn as a true isometric drawing.
from geometry import DETAIL, EDGE
from scenes.redraws._s6 import card_holder, portrait as head

DESCRIPTION = "A desk card holder displays a provider's business card with a portrait, name lines and a service mark."


def provider_face(s, ink=EDGE):
    f = card_holder(s, ink=ink)
    f.box(8, 22, 26, 30, 3, DETAIL)
    head(f, 21, 37, 22, EDGE)
    f.rows(42, 48, (40, 30), 6)
    f.rows(42, 30, (46, 46, 30), 5)
    return f


def draw(s):
    provider_face(s)
