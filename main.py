import os
import shutil


def emit_scene():
    root = os.path.dirname(os.path.realpath(__file__))
    picture = os.path.join(root, "scene.jpg")
    if not os.path.isfile(picture) or os.path.getsize(picture) == 0:
        raise SystemExit("scene.jpg is missing or empty")
    with open(picture, "rb") as stream:
        magic = stream.read(3)
    if magic != b"\xff\xd8\xff":
        raise SystemExit("scene.jpg is not a JPEG image")
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.png")
    shutil.copyfile(picture, target)
    if os.path.getsize(target) != os.path.getsize(picture):
        raise SystemExit("copied entry does not match scene.jpg size")


if __name__ == "__main__":
    emit_scene()
