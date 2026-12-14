# r: Read / baca file
# w: Write / timpa tulis dengan isi file
# a: Append / tambahkan sesuatu di akhir isi file

from pathlib import Path

# Get self dir
script = Path(__file__).resolve().parent
file_path  = script / "test.txt"

# baca file dengan aman
# [with] sama saja dengan [try..finally]
with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()
    print(content)