from scenes.redraws._s1 import BOLD, badge, certificate_face, easel_stand, frame

DESCRIPTION = "A framed certificate on a desk easel shows its ribbon seal beside a refresh badge for renewal."


def draw(s):
    at = easel_stand(s, 0, 20, 96, 70)
    inner = frame(s, at, 96, 70, 4)
    certificate_face(s, inner, 88, 62, seal_ink=BOLD)
    badge(s, "refresh", 92, 24, 14, 12)
