import os

TEXT = ""
def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

def main() -> None:
    line = (
        "My alarm went off at 6, I congratulated it, "
        "and we both went back to sleep to celebrate."
    ).strip()
    assert 1 <= len(line) <= 120, len(line)
    folder = output_dir()
    try:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)

if __name__ == "__main__":
    main()
