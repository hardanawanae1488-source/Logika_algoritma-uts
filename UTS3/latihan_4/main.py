from utils import hitung_total, hitung_diskon, total_setelah_diskon

print("Latihan 4:")

# Input daftar harga barang
harga_barang = list(map(int, input("Masukkan Daftar Harga Barang yang dibeli: ").split()))

# Hitung total
total = hitung_total(harga_barang)
print(f"Total Pembayaran: {total}")

# Hitung diskon
diskon = hitung_diskon(total)
print(f"Diskon: {diskon}")

# Total setelah diskon
total_akhir = total_setelah_diskon(total, diskon)
print(f"Total Pembayaran Setelah Diskon: {total_akhir}")