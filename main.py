"""Last Words at One Percent: the single line a phone battery says at 1%
before the screen goes black. Writes one line to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
Deterministic: fixed text, no randomness, no network, no time.
"""

from pathlib import Path

ENTRY = (
    "I survived 1,204 charges, two drops down the stairs, and one swim "
    "in the toilet \u2014 and you kill me for one more episode of a show "
    "you don't even like."
)


def build_entry() -> str:
    text = ENTRY + "\n"
    assert 1 <= len(text.strip()) <= 200, "gate: entry must be 1-200 chars"
    assert "\n" not in text.strip(), "entry must be a single line"
    return text


def main() -> None:
    text = build_entry()
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    # make.fun collects /output as another user: leave it world-readable.
    out_path.chmod(0o644)
    print(text, end="")


if __name__ == "__main__":
    main()
