def hitung_rata_rata(nilai):
    return sum(nilai) / len(nilai)

def cek_kelulusan(rata_rata, standar_kelulusan):
    if rata_rata >= standar_kelulusan:
        return "Lulus"
    else:
        return "Tidak Lulus"