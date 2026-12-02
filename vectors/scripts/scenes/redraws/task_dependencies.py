from geometry import EDGE
from scenes.redraws.task_created import task_card


DESCRIPTION = "Three index task cards stand in desk holders, with right-angle connectors on the desk running from the first card to the two downstream ones."


def diagram_plane(x, z):
    return .59*x, -.41*x - .21*z, .96*z


def task_node(s, x, z, width, height, *, plane=diagram_plane):
    def point(u, v):
        return plane(x + width*u/92, z + height*v/71)
    task_card(s, point, compact=True)



def draw(s):
    from scenes.redraws._kit import arrow
    from scenes.redraws._s8 import BOLD, EDGE, card_stand, task_face
    for x, y, ink in ((170, -60, EDGE), (0, 10, BOLD), (170, 90, EDGE)):
        c = card_stand(s, x, y, 80, 60, ink)
        task_face(c, 80, 60)
    arrow(s, [(98, 10, 0), (134, 10, 0), (134, -60, 0), (160, -60, 0)], BOLD, 6)
    arrow(s, [(134, 10, 0), (134, 90, 0), (160, 90, 0)], BOLD, 6)
