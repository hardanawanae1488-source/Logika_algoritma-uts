# utils.py

def hitung_total(harga_list):
    return sum(harga_list)

def hitung_pajak(total, persen_pajak=0.1):
    return total * persen_pajak

def hitung_total_setelah_pajak(total, pajak):
    return total + pajak