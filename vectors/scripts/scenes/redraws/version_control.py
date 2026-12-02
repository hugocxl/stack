from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, cylinder, top

DESCRIPTION = "On a track board, a branch leaves the main line of commit pegs and rejoins it downstream at a bold merge peg."


def draw(s):
    board = top(s, 0, 80, 0)
    board.plate(__import__("geometry").rounded(0, 0, 170, 80, 8), 6)
    main = [(10, 26), (160, 26)]
    board.line(main, DETAIL)
    branch = [(40, 26), (52, 38), (60, 52), (120, 52), (128, 38), (140, 26)]
    from scenes.redraws._s9 import arc_pts
    board.line([(40, 26)] + arc_pts(40, 52, 26, -90, 0, 10)[1:] + [(66, 52), (114, 52)] + arc_pts(140, 52, 26, 180, 270, 10), DETAIL)
    pegs = [(16, 26), (40, 26), (70, 26), (100, 26), (140, 26), (160, 26), (80, 52), (100, 52)]
    for x, y in sorted(pegs, key=lambda p: -p[1] + p[0]*0):
        cylinder(s, x, 80 - y, 0, 5, 5, BOLD if (x, y) == (140, 26) else EDGE)
