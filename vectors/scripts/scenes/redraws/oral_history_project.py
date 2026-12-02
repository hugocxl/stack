from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'An archival cassette tape shows its two reels through the window, a microphone emblem and a recorded waveform on its label.'


def draw(s):
    f = lean(s, 0, 0, 0, 10)
    f.plate(rr(130, 82, 5), 9)
    f.rect(6, 6, 118, 70, 3, DETAIL)
    f.loop([(30, 0), (100, 0), (94, 14), (36, 14)], EDGE)
    for x in (40, 106):
        f.circle(x - 0, 7, 1.6, DETAIL) if False else None
    f.rect(10, 44, 110, 28, 2, EDGE)
    f.at(0, 0, 0).circle(19, 58, 5, EDGE)
    f.line([(17, 60), (17, 56)], EDGE)
    f.line([(21, 60), (21, 56)], EDGE)
    f.line([(16, 56), (19, 53), (22, 56)], EDGE)
    f.line([(19, 53), (19, 50)], EDGE)
    bars(f, 30, 58, [3, 6, 10, 7, 12, 9, 4, 8, 11, 6, 3, 7, 10, 12, 8, 5, 9, 6, 3, 8, 11, 7, 4], 1.4, 2.4, BOLD)
    f.rect(34, 18, 62, 22, 8, EDGE)
    for x in (48, 82):
        f.circle(x, 29, 9, DETAIL)
        f.circle(x, 29, 4.5, EDGE)
        for a in range(0, 360, 60):
            f.line([(x + 3*cos(radians(a)), 29 + 3*sin(radians(a))), (x + 4.5*cos(radians(a)), 29 + 4.5*sin(radians(a)))], DETAIL)
    f.circle(14, 14, 2, DETAIL)
    f.circle(116, 14, 2, DETAIL)
