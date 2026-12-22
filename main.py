import os

TEXT = (
    "That's not a problem, that's a feature now. Check your oil, "
    "call your mother, and stop texting while driving. - Dad"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
