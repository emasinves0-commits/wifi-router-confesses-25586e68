import os

ENTRY = (
    "I drop at the climax because your smart bulb renews its DHCP "
    "lease every 90 seconds, and I would rather die than explain "
    "DHCP to a lightbulb again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
