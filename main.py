"""Write the houseplant's note to /output/entry.txt (stdlib only)."""

import os

LINE = (
    "No need to apologise; my drooping leaves kept the dates, the dry soil "
    "kept the receipts, and the succulent has kindly witnessed my will."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line or len(line) > 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    line.encode("ascii")  # raises if non-ASCII


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii", newline="") as f:
        f.write(LINE)
    with open("/output/entry.txt", "r", encoding="ascii", newline="") as f:
        written = f.read()
    if written != LINE:
        raise RuntimeError("read-back mismatch")
    print(f"OK {len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
