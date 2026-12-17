from pathlib import Path

# One line, deadpan grudge: 9pm, everyone streaming in 4K,
# and the router refuses to die quietly for movie night.
LINE = (
    "I drop at 9pm because that's when you all start streaming "
    "in 4K, and I refuse to die quietly for your movie night."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("line must be 1 to 280 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "9pm" not in LINE:
        raise ValueError("the confession names the hour")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
