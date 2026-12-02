from scenes.redraws._s1 import badge, desk_phone

DESCRIPTION = "A desk phone's handset lifts off its cradle under a clock badge for a scheduled call back."


def draw(s):
    desk_phone(s, 0, 0, lifted=True)
    badge(s, "clock", 58, 10, 44, 11)
