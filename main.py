"""One Line to Your Boss You'd Never Send.

Writes one line to /output/entry.txt: the message typed, read once,
and deleted, said plainly because there are no consequences here.
The line is fixed so every run writes the same bytes; the harness
provides /output.
"""

from pathlib import Path

# One mechanism only: the boss joins the project at the one moment
# that needs no work, the acceptance speech. The witness detail is
# the award, the sting is where he showed up, and the last word is
# the punch.
ENTRY = (
    "Congrats on the award for the project you joined "
    "in the acceptance speech."
)


def main() -> None:
    # The gate wants one UTF-8 line of 1-200 characters, not only
    # whitespace; fail loudly here rather than write a dead entry.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
