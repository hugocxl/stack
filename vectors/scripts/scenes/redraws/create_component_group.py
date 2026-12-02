from scenes.redraws._s1 import BOLD, DETAIL, badge, baseplate, brick

DESCRIPTION = "Three bricks snap together on a small baseplate to form one group, with a plus badge for the new group."


def draw(s):
    baseplate(s, 0, 0, 6, 4)
    brick(s, 0, 0, 3.2, 2, 4)
    brick(s, 16, 0, 3.2, 4, 2)
    brick(s, 16, 16, 3.2, 4, 2)
    brick(s, 8, 8, 12.8, 4, 2, BOLD)
    badge(s, "plus", 52, 34, 22, 9)
