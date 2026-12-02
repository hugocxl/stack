from scenes.redraws.upload_complete import cloud

DESCRIPTION = "A thick cloud with a raised upload arrow has its progress track held partway, with a pause badge."


def draw(s):
    cloud(s, .46, "pause")
