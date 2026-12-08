"""Write the one-line secret diary entry to /output/entry.txt."""

from pathlib import Path

# Final line (90 chars): one delete-vs-logs beat. He deletes nightly,
# my logs kept the count anyway: 31 resignation drafts since March,
# zero sent. The flat closer is the machine keeping score.
ENTRY = (
    "My logs kept what he deletes nightly: 31 drafts of his resignation "
    "since March, zero sent."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1..280"
    assert text.endswith("."), "entry must end with a full stop"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert text.count("!") == 0 and text.count("?") == 0, "single sentence only"

    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
