from pathlib import Path

# get self dir
script = Path(__file__).resolve().parent
file_path = script / "test.txt"

with open(file_path, "w", encoding="utf-8") as file:
    content = file.write("Retep, 80, 75, 90")
    file.close()