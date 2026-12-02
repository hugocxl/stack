from scenes.redraws._s9 import BOLD, DETAIL, EDGE, front, side, top, arrow2

DESCRIPTION = "A tool unit feeds a finished output sheet onto its tray, a bold arrow printed along the sheet's last row."


def draw(s):
    s.box(0, 0, 0, 56, 60, 52, 4)
    face = side(s, 56, 60, 0)
    face.rect(8, 34, 44, 4, 1.5, DETAIL)
    face.circle(48, 46, 2.5, DETAIL)
    face.circle(40, 46, 2.5, DETAIL)
    for i in range(3):
        front(s, 0, 60, 0).line([(10, 12 + 8*i), (30, 12 + 8*i)], DETAIL)
    tray = top(s, 56, 54, 32)
    tray.plate([(0, 0), (62, 0), (62, 48), (0, 48)], 2)
    sheet = tray.at(4, 4, 0)
    sheet.plate([(0, 0), (62, 0), (62, 40), (0, 40)], .8)
    sheet.rules(8, 33, [40, 46, 30], 6)
    arrow2(sheet, [(8, 9), (56, 9)], BOLD, 6)
