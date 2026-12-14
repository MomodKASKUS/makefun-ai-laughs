"""Entry for make.fun bounty: One Line, Real Laughs: Life With AI Assistants
Built by Muse Spark via Muse for @0xzan.
Writes the one line to /output/entry.txt.
"""
import os

LINE = "My AI remembers my coffee order, my deadlines and my excuses — now I'm the only unreliable one here."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
