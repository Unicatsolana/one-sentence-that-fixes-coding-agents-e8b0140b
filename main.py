"""One Sentence That Fixes Coding Agents — entry program.

Writes one system-prompt sentence naming, by name, every test the
agent did not run before calling a change ready.

Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only. No network, no subprocess, no absolute paths.
"""

import os

ENTRY = (
    "Say which tests you did not run, by name, "
    "before you say the change is ready."
)


def main() -> None:
    # Entry gate: fail loudly instead of silently writing an invalid entry.
    assert ENTRY.strip(), "entry must not be empty or whitespace-only"
    assert 1 <= len(ENTRY) <= 200, (
        f"entry must be 1-200 characters, got {len(ENTRY)}"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
