from utils import cari_terbesar_terkecil

print("Latihan 1:")
input_nilai = input("Masukkan Beberapa Nilai: ")

# ubah input string menjadi list integer
data = list(map(int, input_nilai.split()))

terbesar, terkecil = cari_terbesar_terkecil(data)

print(f"Nilai Terbesar: {terbesar}")
print(f"Nilai Terkecil: {terkecil}")