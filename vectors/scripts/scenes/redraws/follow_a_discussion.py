from geometry import DETAIL
from scenes.redraws._kit import _screen, badge
from scenes.redraws._sf import BACK, bubble, plate, screen

DESCRIPTION = "A pair of binoculars on a tripod head stays trained on the conversation, its eyepieces toward the viewer."


def discussion_bell(s):
    """A thick message bubble; returns the point for a corner badge."""
    at = screen()
    b = lambda u, v: at(u - 56, v - 36)
    plate(s, b, bubble(112, 76, 24, (.24, 14, 16)), 9, BACK)
    for v, w in ((50, 64), (34, 44)):
        s.line([b(22, v), b(22 + w, v)], DETAIL)
    return _screen(0, 0, 0, 56, 34)


def draw(s):
    """Binoculars on a small tripod head, trained on something out of frame."""
    from scenes.redraws._s3 import BOLD as B, EDGE as E, drum_y
    from geometry import oval
    for foot in ((-30, -20, 0), (30, -10, 0), (0, 30, 0)):
        s.tube([(0, 0, 40), foot], 1.4, E)
    s.box(-6, -6, 38, 12, 12, 6, 1.5)
    s.box(-4, -4, 44, 8, 8, 6, 1)
    for x in (-13, 13):
        drum_y(s, -34, 6, x, 62, 11)
    s.box(-6, -14, 56, 12, 14, 12, 2)
    for x in (-13, 13):
        end = drum_y(s, 6, 16, x, 62, 9, B)
        s.line([end(a, b) for a, b in oval(0, 0, 6, 6, count=36)], DETAIL)
    s.tube([(0, -10, 70), (0, -10, 76)], 3)
