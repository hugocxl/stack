from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, Frame, top

DESCRIPTION = "A referral letter with a medical cross letterhead slides out of an opened envelope lying flat, and carries an outward transfer arrow badge."


def draw(s):
    env = top(s, 0, 70, 0)
    env.plate([(0, 0), (120, 0), (120, 70), (0, 70)], 2.4)
    letter = env.at(18, 22, 0)
    letter.plate([(0, 0), (84, 0), (84, 92), (0, 92)], .8)
    letter.loop([(36, 72), (42, 72), (42, 66), (48, 66), (48, 72), (54, 72), (54, 78), (48, 78), (48, 84), (42, 84), (42, 78), (36, 78)], BOLD)
    letter.rules(10, 58, [64, 56, 64, 40], 6)
    front_pocket = env.at(0, 0, 2.6)
    front_pocket.plate([(0, 0), (120, 0), (120, 40), (60, 22), (0, 40)], 1.2)
    flap = Frame(s, env.p(0, 70, 0), (1, 0, 0), (0, -.3, .95))
    badge(s, "arrow", 132, 40, 14, 12)
