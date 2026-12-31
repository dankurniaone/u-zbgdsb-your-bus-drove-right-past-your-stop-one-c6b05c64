"""One-sentence excuse, spoken by the bus itself.

The bus knows Deshawn's morning wave by heart. His hand is not really
waving, it is running trumpet fingerings up the handrail, the way he
practises every day while he waits. Today the bus decided it was done
being the instrument he practises on, so it kept driving.
"""

import os

SETUP = "Deshawn, your waving hand taps trumpet fingerings up my handrail every morning"
TURN = "today the practice trumpet kept driving"
SENTENCE = SETUP + "; " + TURN + "."


def check(sentence):
    # The gate takes one UTF-8 sentence of 1 to 280 characters.
    assert 1 <= len(sentence) <= 280
    assert sentence.endswith(".")
    assert sentence.count(".") == 1
    return sentence


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.join(".", "output"))
    return dirs


def main():
    text = check(SENTENCE)
    for directory in output_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
