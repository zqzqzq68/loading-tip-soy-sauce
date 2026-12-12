"""Write one loading screen tip for surviving everyday adult life."""

from pathlib import Path

TIP = (
    "Tip: Check the fridge before grocery shopping, "
    "or you will unlock your third bottle of soy sauce."
)


def validate(tip: str) -> None:
    words = tip.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"tip must be 1-25 words, got {len(words)}")
    if not 1 <= len(tip) <= 160:
        raise ValueError(f"tip must be 1-160 characters, got {len(tip)}")
    if tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be a single sentence ending in a period")
    if " you " not in f" {tip.lower()} ":
        raise ValueError("tip must speak to the player in the second person")


def output_path() -> Path:
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        return Path("entry.txt")


def main() -> None:
    validate(TIP)
    target = output_path()
    target.write_text(TIP + "\n", encoding="utf-8")
    print(TIP)


if __name__ == "__main__":
    main()
