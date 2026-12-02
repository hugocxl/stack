from scenes.redraws._s3 import BOLD, file_folder, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A manila folder stands open with its papers showing, its tab carrying a freshly written bold label."


def draw(s):
    file_folder(s, label=BOLD)
    tab = left_face(0, .02, 0)
    rrect(s, tab, 86*.3, 63, 86*.26, 6, 1, BOLD)
    s.line([tab(86*.52 + 2, 62), tab(86*.52 + 2, 70)], BOLD)
