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
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HOT_TAKE + "\n")


if __name__ == "__main__":
    main()
