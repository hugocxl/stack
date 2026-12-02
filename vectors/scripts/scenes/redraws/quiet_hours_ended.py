from geometry import BOLD, DETAIL
from scenes.redraws._s6 import alarm_clock

DESCRIPTION = "A twin-bell alarm clock rings again, its striker in bold between the bells, as quiet hours end."


def draw(s):
    f = alarm_clock(s, ringing=True)
    f.line([(0, 0), (0, 16)], BOLD)
    f.line([(0, 0), (12, 4)], BOLD)
    f.oval(0, 0, 1.6, 1.6, DETAIL)
    for k, r in enumerate((40, 48)):
        for sgn in (-1, 1):
            f.line([(sgn*r*__import__("math").cos(a/57.3), 30 + r*__import__("math").sin(a/57.3) - r + 8) for a in range(60, 121, 10)][::sgn], DETAIL)
