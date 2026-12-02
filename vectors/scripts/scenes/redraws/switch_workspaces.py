from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arrow2, browser, monitor

DESCRIPTION = "Two desktop displays side by side show workspaces with sidebars, a pair of opposing arrows bridging their title bars."


def draw(s):
    for i, x in enumerate((0, 110)):
        g = monitor(s, x, 0, 0, 96, 62)
        browser(g, 88, 54)
        g.rect(26, 6, 56, 34, 2, BOLD if i else DETAIL)
    f = __import__("scenes.redraws._s8", fromlist=["front"]).front(s, 0, 4, 22)
    arrow2(f, [(92, 66), (114, 66)], BOLD, 5)
    arrow2(f, [(114, 58), (92, 58)], BOLD, 5)
