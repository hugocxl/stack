from scenes.redraws._s3 import funnel_stand, token

DESCRIPTION = "A filter funnel on a lab stand drains into a beaker as a small desk calendar drops into its mouth as the criterion."


def draw(s):
    x, y, z = funnel_stand(s, fill=14)
    token(s, "calendar", x, y, z + 8)
