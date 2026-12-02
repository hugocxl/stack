from geometry import BOLD, DETAIL
from scenes.redraws._s6 import badge, block, slab

DESCRIPTION = "A printed pad of recovery codes lies ready with tear-off stubs along its edge, one stub torn loose in bold."


def draw(s):
    block(s, 0, 0, 0, 80, 100, 10, 1)
    f = slab(s, 0, 0, 10, 80, 100, .8)
    f.line([(0, 16), (80, 16)], DETAIL, dashed=True)
    f.box(0, 0, 80, 16, 0, DETAIL)
    for j in range(5):
        for i in range(2):
            f.box(8 + i*36, 24 + j*14, 28, 9, 1, DETAIL)
            for k in range(4):
                f.oval(13 + i*36 + k*6, 28.5 + j*14, 1.1, 1.1, DETAIL)
    st = slab(s, 90, 70, 0, 40, 22, .8, 0, BOLD)
    for k in range(4):
        st.oval(10 + k*6, 11, 1.1, 1.1, BOLD)
    badge(s, "check", 104, 40, 20, 13)
