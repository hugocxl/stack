from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A balance scale holds two equal coin stacks in its pans, its beam resting exactly level.'


def draw(s):
    s.disk(0, 0, 0, 26, 26, 5)
    post(s, 0, 0, 5, 74, 2.6)
    from scenes.redraws._sf import coin_stack
    for x in (-56, 56):
        for dy in (-8, 8):
            s.line([(x, dy*.0, 80), (x + dy, -dy*.3, 32)], DETAIL) if dy < 0 else None
        s.line([(x, 0, 80), (x - 16, 0, 32)], DETAIL)
        s.line([(x, 0, 80), (x, -16, 32)], DETAIL)
        s.disk(x, 0, 28, 22, 22, 4)
        s.ellipse(x, 0, 32, 18, 18, DETAIL)
        coin_stack(s, x, 0, 32, 10, 5, 3.4)
        s.line([(x, 0, 80), (x + 16, 0, 32)], DETAIL)
        s.line([(x, 0, 80), (x, 16, 32)], DETAIL)
    b = block(s, -60, -2, 78, 120, 4, 5, BOLD)
    s.disk(0, 0, 83, 4, 4, 4)
