import os

LINE = "Listen, give me nine more minutes and I'll skip the shower, wear yesterday's shirt, and blame traffic again like a professional."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
