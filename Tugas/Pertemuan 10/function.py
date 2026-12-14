# Function
# Function merupakan blok kode yang dapat dipanggil berulang kali
# Manfaat: reusability, struktur kode yang clean, modular, mudah diuji

# Contoh function
def hitungVolBalok(panjang: float, lebar: float, tinggi: float):
    return (panjang * lebar * tinggi)

# Contoh pemakaian
print(f'Volume balok: {hitungVolBalok(12, 7, 3)}')

def cek(a, b = 3):
    return a * b

print(cek(2))