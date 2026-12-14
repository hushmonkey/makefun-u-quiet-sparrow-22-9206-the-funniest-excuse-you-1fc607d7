import os

TEXT = "My alarm went off at 6, I congratulated it, and we both went back to sleep to celebrate."

def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 120, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
