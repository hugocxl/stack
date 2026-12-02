from scenes.redraws.review_approved import review_document

DESCRIPTION = "A review proof lies on a desk mat with margin flags marking its annotations, a clock badge standing on its corner."


def draw(s):
    review_document(s, "clock")
