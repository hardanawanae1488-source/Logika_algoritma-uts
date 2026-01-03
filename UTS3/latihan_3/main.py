import utils

print("Latihan 3:")

nilai_input = input("Masukkan Daftar Nilai Tugas Mahasiswa: ")
nilai_list = list(map(int, nilai_input.split()))

standar_kelulusan = int(input("Masukkan Standar Kelulusan: "))

rata_rata = utils.hitung_rata_rata(nilai_list)
keterangan = utils.cek_kelulusan(rata_rata, standar_kelulusan)

print(f"Nilai Rata - Rata: {rata_rata:.2f}")
print(f"Keterangan: {keterangan}")