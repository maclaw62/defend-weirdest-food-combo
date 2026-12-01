"""Write the entry's one-line defense of a weird food combo."""

import os

line = (
    "Peanut butter on a pickle is a crunchy, salty hug for your "
    "taste buds, and anyone who doubts it has clearly never heard "
    "that crunch."
)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
