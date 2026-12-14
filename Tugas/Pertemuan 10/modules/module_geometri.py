import math
# Module geometry

def luasPersegi(sisi: float):
    return f'{(sisi * sisi):.2f}'

def luasLingkaran(jari: float):
    return f'{math.pi * (jari ** 2):.2f}'

def volumeBalok(panjang: float, lebar: float, tinggi: float):
    return f'{(panjang * lebar * tinggi):.2f}'