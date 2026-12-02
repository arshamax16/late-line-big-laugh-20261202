import os

LINE = "Sorry I'm late — I set five alarms and they all unionized on me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
