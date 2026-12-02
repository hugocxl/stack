from scenes.redraws.upload_complete import cloud

DESCRIPTION = "A thick cloud with a raised upload arrow has its progress track stopped partway, with an X badge."


def draw(s):
    cloud(s, .46, "x")
