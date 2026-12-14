from pathlib import Path

# Get self dir
script = Path(__file__).resolve().parent
file_path  = script / "test.txt"

# baca file dengan aman
# [with] sama saja dengan [try..finally]
with open(file_path, "a", encoding="utf-8") as file:
    content = file.write(f"\nbaris baru")
    file.close()