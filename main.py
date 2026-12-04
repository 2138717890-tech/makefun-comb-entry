"""Write a one-line sales pitch for premium snow to /output/entry.txt."""

import os

NOTE = 'Premium snow, by the crate, for Antarctic penguins: $49 a crate — because even the best-dressed birds on Earth deserve a whiter carpet, delivered daily, satisfaction frozen solid.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()