def input_nilai_mahasiswa(no_mahasiswa):
    """
    Meminta input nilai mahasiswa (4 nilai)
    """
    nilai = list(
        map(int, input(f"Masukkan Nilai Mahasiswa {no_mahasiswa}: ").split())
    )
    return nilai


def hitung_rata_rata(nilai):
    """
    Menghitung rata-rata dari list nilai
    """
    return sum(nilai) / len(nilai)