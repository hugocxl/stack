from scenes.redraws._s4 import *

DESCRIPTION = "A handheld field recorder with crossed stereo microphones on top shows a waveform on its small screen."


def draw(s):
    s.box(0, 0, 0, 60, 26, 110, 8)
    f = F(0, 26, 0)
    rect(s, f, 8, 64, 44, 30, 3, EDGE)
    wave = [(12 + k*2, 79 + (8 if k in (6, 7, 13) else 4 if k % 3 else 1)*(1 if k % 2 else -1)) for k in range(18)]
    path(s, f, wave, BOLD)
    for i, (u, v) in enumerate(((16, 44), (44, 44), (30, 30), (16, 16), (44, 16))):
        circle(s, f, u, v, 5 if i == 2 else 4, BOLD if i == 2 else EDGE)
    circle(s, f, 30, 30, 2, BOLD)
    s.box(6, 3, 110, 48, 20, 10, 4)
    for dx in (-1, 1):
        s.tube([(30 + dx*4, 13, 120), (30 + dx*20, 13, 142)], 7)
        s.tube([(30 + dx*20, 13, 142), (30 + dx*24, 13, 147)], 7.6)
