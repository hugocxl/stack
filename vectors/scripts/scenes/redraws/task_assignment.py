from geometry import EDGE, rounded
from scenes.redraws._w2 import closed_outline, profile_mark, upright_face
from scenes.redraws.task_created import task_card, task_plane
from scenes.redraws._s8 import BOLD, DETAIL, profile, task

DESCRIPTION = "An index task card stands in a desk holder, a small profile ID tab clipped bold onto its owner row."


def profile_id(s, point, x, z, width, height):
    """A physical ID tab with a printed profile seal."""
    upright_face(s, point, rounded(x, z, width, height, 3), 3)
    closed_outline(s, point, rounded(x + width*.33, z + height*.8, width*.34, 3, 1.5), EDGE)
    profile_mark(s, point, x + width/2, z + height*.42, width*.35)



def draw(s):
    card = task(s, owner=True)
    tab = card.at(0, 0, 3)
    tab.plate(rounded(8, 4, 30, 22, 3), 1.6, BOLD)
    profile(tab, 16, 15, 6, BOLD)
    tab.line([(26, 17), (34, 17)], DETAIL)
    card.at(0, 0, 0).raised(rounded(18, 22, 10, 8, 2), 3)
