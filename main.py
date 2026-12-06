"""Write the studio's delay excuse to /output/entry.txt.

One sentence in the voice of a blog post that is quietly going wrong; the
last clause carries the joke.
"""

import os

LINE = (
    "We're delaying the game because our NPCs are in group therapy over players "
    "skipping dialogue, and the healing arc is longer than the plot."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
