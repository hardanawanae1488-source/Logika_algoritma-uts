from utils import pembulatan_desimal

print("Latihan 7:")
bilangan = float(input("Masukkan Bilangan Desimal: "))
digit = int(input("Masukkan Jumlah Digit: "))

hasil = pembulatan_desimal(bilangan, digit)
print(hasil)