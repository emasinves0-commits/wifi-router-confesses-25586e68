import os

ENTRY = (
    "I die at 9:47, right at 'the killer is\u2014', because your ex "
    "pays me $5 a night to ruin your finale until you return her "
    "hoodie. I'm $480 up; she's in no hurry."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
