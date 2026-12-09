import os

LINE = "Sorry I'm late — my alarm looked like a prompt injection, so I safely ignored it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
