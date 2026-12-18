from pathlib import Path

# One sentence, deadpan confession: Grandma added the router
# to the prayer chain, and now it needs Sundays off.
LINE = (
    "I drop at 9pm because Grandma put me in the church "
    "ladies' prayer chain and now I need Sundays off."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("line must be 1 to 280 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "9pm" not in LINE or "prayer chain" not in LINE:
        raise ValueError("hour plus grudge, deadpan")
    if LINE.count(".") != 1:
        raise ValueError("one sentence only")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
