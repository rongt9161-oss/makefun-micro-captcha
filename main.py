import os

# Entry for make.fun: Funniest CAPTCHA One-Liner.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Please select all squares containing a traffic light — and, while you're at it, one containing the last shred of your dignity for clicking 'I'm not a robot' for the ninth time today."
# 182 characters — inside the 200 character maximum. One sentence, no trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
