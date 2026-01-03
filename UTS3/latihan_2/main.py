from utils import hitung_total

print("Latihan 2:")

data = input("Masukkan Daftar Harga Barang yang dibeli: ")
daftar_harga = list(map(int, data.split()))

total = hitung_total(daftar_harga)
print("Total Pembayaran:", total)