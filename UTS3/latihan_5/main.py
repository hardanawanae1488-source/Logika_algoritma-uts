# main.py

from utils import format_rupiah

print("Latihan 5")
nilai_uang = int(input("Masukkan Nilai Uang: "))

hasil = format_rupiah(nilai_uang)
print("Nilai Uang:", hasil)