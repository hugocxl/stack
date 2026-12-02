from scenes.redraws._kit import badge
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, drum_x, fx, fy, panel, post, rrect, seg
from scenes.redraws._sf import left_face, right_face

DESCRIPTION = "An envelope sticks back out of the open end of a curbside mailbox with its flag down, beside an x badge."


def draw(s):
    W, L = 36, 70
    post(s, 30, W/2, 0, 52, 3.2)
    s.box(20, W/2 - 10, 0, 20, 20, 3, 1)
    end = drum_x(s, 0, L, W/2, 66, W/2)
    s.box(0, 0, 50, L, W, 16, 1)
    side = fy(0, W, 50)
    seg(s, side, (4, 3), (L - 4, 3))
    # The flag lies down along the near side.
    flag = left_face(10, W + .5, 56)
    panel(s, flag, 30, 4, 1, .8, back=(0, -1, 0))
    s.box(36, W, 56, 6, 2, 12, .6)
    # The door end, and the envelope poking out of it.
    door = fx(L, W, 50)
    rrect(s, door, W/2 - 5, 22, 10, 3, 1, DETAIL)
    env = right_face(L + .6, W - 6, 54)
    panel(s, env, 24, 26, .8, .8, BOLD, back=(-1, 0, 0))
    s.line([env(0, 26), env(12, 16), env(24, 26)], BOLD)
    badge(s, "x", L + 4, W + 10, 40, 12)
