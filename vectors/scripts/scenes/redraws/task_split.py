from scenes.redraws._kit import arrow
from scenes.redraws._s8 import BOLD, card_stand, task_face
from scenes.redraws.task_dependencies import task_node  # noqa: F401  (kept for other figures)

DESCRIPTION = "A forked arrow on the desk leads from one parent index card in its holder to two matching child cards in front of it."


def draw(s):
    c = card_stand(s, 0, 10, 90, 66)
    task_face(c, 90, 66)
    for y in (-50, 80):
        c = card_stand(s, 160, y, 64, 48, BOLD)
        task_face(c, 64, 48)
    arrow(s, [(106, 10, 0), (130, 10, 0)], BOLD, 0.01)
    arrow(s, [(130, 10, 0), (150, -30, 0)], BOLD, 6)
    arrow(s, [(130, 10, 0), (150, 60, 0)], BOLD, 6)
