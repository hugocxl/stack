from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws.unsaved_changes import floppy

DESCRIPTION = "A floppy disk lies with its write-protect tab slid open, and a slash badge stands at that corner to show the disk is read-only."


def draw(s):
    lab = floppy(s)
    d = __import__("scenes.redraws._s8", fromlist=["top"]).top(s, 0, 90, 3.4)
    d.rect(80, 4, 6, 8, 1, BOLD)
    d.rect(81.5, 8, 3, 3, .5, BOLD)
    badge(s, "slash", 92, 96, 14, 12)
