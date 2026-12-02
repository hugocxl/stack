from scenes.redraws._kit import warning
from scenes.redraws.review_approved import review_document

DESCRIPTION = "A review proof with margin flags has one line boxed in bold, and a warning triangle stands at the end of that line."


def draw(s):
    top = review_document(s, None, boxed=True)
    p = top.at(70, 54)
    warning(s, p[0] + 16, p[1], p[2], 24)
