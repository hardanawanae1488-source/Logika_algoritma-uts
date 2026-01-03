from utils import input_nilai_mahasiswa, hitung_rata_rata

print("Latihan 9:")

jumlah_mahasiswa = int(input("Masukkan Jumlah Mahasiswa: "))

data_nilai = []

for i in range(1, jumlah_mahasiswa + 1):
    nilai = input_nilai_mahasiswa(i)
    data_nilai.append(nilai)

print()
for i, nilai in enumerate(data_nilai, start=1):
    rata_rata = hitung_rata_rata(nilai)
    print(f"Rata - Rata Nilai Mahasiswa {i}: {rata_rata:.2f}")