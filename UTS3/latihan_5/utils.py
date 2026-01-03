# utils.py

def format_rupiah(angka):
    """
    Mengubah angka menjadi format Rupiah
    Contoh: 7568587567 -> Rp. 7.568.587.567
    """
    return f"Rp. {angka:,}".replace(",", ".")