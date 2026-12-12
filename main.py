import os

ENTRY = "Your session has expired, along with the 47 tabs, the unsaved form, and whatever motivation you had left."
MAX_CHARS = 199


def main():
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote entry.txt: {len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
