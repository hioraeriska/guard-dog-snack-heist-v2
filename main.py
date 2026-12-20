import os
import shutil


def emit_scene():
    root = os.path.dirname(os.path.realpath(__file__))
    picture = os.path.join(root, "scene.jpg")
    with open(picture, "rb") as stream:
        magic = stream.read(3)
    if magic != b"\xff\xd8\xff":
        raise SystemExit("scene.jpg is not a JPEG image")
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    shutil.copyfile(picture, os.path.join(destination, "entry.png"))


if __name__ == "__main__":
    emit_scene()
