import os

TEXT = (
    "I did see you waving — I just assumed anyone that cheerful at 7 a.m. "
    "was greeting the bus behind me, the one that stops for optimists."
)


def main() -> None:
    text = " ".join(TEXT.split())
    if not 1 <= len(text) <= 280 or "\n" in text:
        raise ValueError("entry must be one line of 1-280 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
