import os

REVIEW = (
    "★★☆☆☆ I'm the packet he swore was 'emergency only' on Sunday; "
    "at 2:13am my steam fogs his glasses, Face ID quits, and he "
    "unlocks his phone with broth-slick thumbs. Would not be eaten again."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    assert "\n" not in REVIEW
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
