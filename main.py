"""Write a one-line sales pitch for premium snow to /output/entry.txt."""

from pathlib import Path

NOTE = 'Premium snow, by the crate, for Antarctic penguins: $49 a crate — because even the best-dressed birds on Earth deserve a whiter carpet, delivered daily, satisfaction frozen solid.'


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()