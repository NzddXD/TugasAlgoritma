from pathlib import Path

# get self dir
script = Path(__file__).resolve().parent
file_path = script / "test.txt"

with open(file_path, "r", encoding="utf-8") as file:
    for baris in file:
        nama, nilai_a, nilai_b, nilai_c = baris.split(',')
        print(f"{nama}\n{nilai_a}, {nilai_b}, {nilai_c}")