from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws.page_moved import Surface
from scenes.redraws._s2 import front, line, slab
from scenes.redraws._s7 import drawer_cabinet

DESCRIPTION = "In the open drawer of a filing cabinet the replacement folder sticks half way out above the kept files, an X badge beside it."

FILE_OUTLINE = [(0, 0), (57, 0), (57, 57), (39, 75), (0, 75)]
FOLD = [(39, 75), (39, 57), (57, 57)]


def file_page(s, origin=(0, 0, 0), *, side=False):
    page = Surface(s, origin, lean=.29, side=side)
    page.plate(FILE_OUTLINE, 4)
    page.line(FOLD, EDGE)
    return page


def draw(s):
    def folders(z, y0, y1):
        # Hanging folders; the replacement folder stops half way in, rejected.
        outline = [(0, 0), (50, 0), (50, 18), (34, 18), (32, 22), (20, 22), (18, 18), (0, 18)]
        for i, y in enumerate((y0 + 6, y0 + 14, y0 + 22, y0 + 30, y0 + 38)):
            if i == 1:
                slab(s, front(8, y, z + 20), outline, .8, BOLD)
                line(s, front(8, y, z + 20), [(4, 10), (14, 10)], DETAIL)
            else:
                slab(s, front(8, y, z), outline, .8, EDGE)

    cabinet, drawer = drawer_cabinet(s, w=66, d=58, drawers=3, dh=24, out=1, pull=34, ink=EDGE, contents=folders)
    badge(s, "x", 74, 50, 74, 11)
