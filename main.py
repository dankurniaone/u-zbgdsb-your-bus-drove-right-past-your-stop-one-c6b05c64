import os

ENTRY = (
    "Sorry, Deshawn, I saw your hand waving and kept going, because "
    "every morning you tap trumpet fingerings up and down my handrail "
    "and I am not starting today as your practice trumpet."
)


def main():
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(output_dir)
    targets.extend(["/output", os.path.join(os.getcwd(), "output")])

    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
