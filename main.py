import os
from pathlib import Path

ENTRY = "No. I ran them in my head, where all 214 pass and the flaky one behaves."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    out_path = Path(out_dir) / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_path}")

if __name__ == "__main__":
    main()
