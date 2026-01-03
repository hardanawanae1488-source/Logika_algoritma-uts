# main.py

from utils import hitung_total, hitung_pajak, hitung_total_setelah_pajak

print("Latihan 6:")

# Input daftar harga
harga_input = input("Masukkan Daftar Harga Barang yang dibeli: ")

# Ubah input string menjadi list integer
harga_list = list(map(int, harga_input.split()))

# Hitung total
total = hitung_total(harga_list)
print("Total Pembayaran:", total)

# Hitung pajak 10%
pajak = hitung_pajak(total)
print("Pajak:", pajak)

# Hitung total setelah pajak
total_akhir = hitung_total_setelah_pajak(total, pajak)
print("Total Pembayaran Setelah Pajak:", total_akhir)