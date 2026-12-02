from scenes.redraws._s6 import badge, studio_mic

DESCRIPTION = "A broadcast microphone in its shock mount waits for a guest, beside a clock badge for the booked slot."


def draw(s):
    studio_mic(s, 0, 0, 0)
    badge(s, "clock", 34, 26, 20, 13)
