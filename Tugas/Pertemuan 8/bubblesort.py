# Bubble Sort

# Compare dua element berurutan
# Tukar jika urutan salah
# Ulangi

# Tiap iterasi -> elemen terbesar 'bubbles' ke akhir

# Contoh

# Data
num = [10, 60, 20, 40, 30, 50]

# Nested loop
for baris in range(len(num) - 1):
    for kolom in range(len(num) - baris - 1):
        if num[kolom] > num[kolom + 1]:
            num[kolom], num[kolom + 1] = num[kolom + 1], num[kolom]

print('Result: ', num)