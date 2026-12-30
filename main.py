import os

LINE = (
    "Deshawn, I saw you wave with the hand that taps trumpet fingerings "
    "up my handrail every morning, and I kept going: I refuse to start "
    "as your practice trumpet."
)


def write_entry():
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))

    seen = set()
    written = 0
    for target in targets:
        absolute = os.path.abspath(target)
        if absolute in seen:
            continue
        seen.add(absolute)
        try:
            folder = os.path.dirname(absolute)
            os.makedirs(folder, exist_ok=True)
            with open(absolute, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.txt")
    return written


if __name__ == "__main__":
    write_entry()
