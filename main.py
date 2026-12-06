"""Hot Take: one line on AI coding agents.

Writes a single unhedged sentence (1-199 characters) to entry.txt:
in the age of AI coding agents, the senior skill is not prompting,
it is deleting the agent's confident, plausible, wrong code.
Deterministic, standard library only, no network.
"""

import os

HOT_TAKE = (
    "The senior skill in the age of AI coding agents is not prompting, "
    "it is deleting the agent's confident, plausible, wrong code without mercy."
)


def main() -> None:
    if not 1 <= len(HOT_TAKE) <= 199:
        raise ValueError("hot take must be 1-199 characters")
    if HOT_TAKE.strip() != HOT_TAKE or "\n" in HOT_TAKE:
        raise ValueError("hot take must be a single clean line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HOT_TAKE + "\n")
    # Gate counts the file as written, trailing newline included:
    # re-read and confirm it still fits the 1-199 character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not 1 <= len(written) <= 199 or not written.strip():
        raise ValueError("written entry.txt fails the 1-199 character gate")


if __name__ == "__main__":
    main()
