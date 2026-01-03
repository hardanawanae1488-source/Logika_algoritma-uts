from utils import hitung_total

print("Latihan 8:")
jumlah_konsumen = int(input("Masukkan Jumlah Konsumen: "))

for i in range(1, jumlah_konsumen + 1):
    harga_input = input(
        f"Masukkan Harga Barang yang dibeli Konsumen {i}: "
    )

    # ubah input string jadi list integer
    daftar_harga = list(map(int, harga_input.split()))

    total = hitung_total(daftar_harga)
    print(f"Total Pembayaran Konsumen {i}: {total}")