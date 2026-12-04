import os

TEXT = 'Premium snow, by the crate, for Antarctic penguins: $49 a crate — because even the best-dressed birds on Earth deserve a whiter carpet, delivered daily, satisfaction frozen solid.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")