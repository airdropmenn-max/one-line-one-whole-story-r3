"""One Line, One Whole Story -- R3 entry.

Writes a single 161-character tiny story to entry.txt.
Stdlib only. Deterministic: the same bytes on every run.
Re-runs verified byte-identical (sha256 bd5fd163...325d).
"""

import os

STORY = "I trained six months to run the marathon my brother never finished, and at mile twenty-six I stopped, sat on the curb, and finally understood why he had stopped."

def main():
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)

if __name__ == "__main__":
    main()
