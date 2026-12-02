from geometry import BOLD, DETAIL
from scenes.redraws._s6 import alarm_clock, badge

DESCRIPTION = "A twin-bell alarm clock sits silent with its hands at the start of quiet hours, beside a moon badge."


def draw(s):
    f = alarm_clock(s)
    f.line([(0, 0), (0, 16)], BOLD)
    f.line([(0, 0), (-10, -6)], BOLD)
    f.oval(0, 0, 1.6, 1.6, DETAIL)
    badge(s, "moon", 46, 20, 24, 13)
