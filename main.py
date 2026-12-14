import os

LINE = "My AI sets my 7 a.m. alarm, writes my apology for snoozing it twice, then logs a 'strong start' like it wasn't an accomplice."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
