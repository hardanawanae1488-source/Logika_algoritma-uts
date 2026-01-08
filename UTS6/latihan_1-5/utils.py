# utils.py

def nilai_ke_label(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 80:
        return "A-"
    elif nilai >= 75:
        return "B+"
    elif nilai >= 70:
        return "B"
    elif nilai >= 65:
        return "B-"
    elif nilai >= 60:
        return "C+"
    elif nilai >= 55:
        return "C"
    else:
        return "D"


def label_ke_bobot(label):
    bobot = {
        "A": 4.0,
        "A-": 3.75,
        "B+": 3.5,
        "B": 3.0,
        "B-": 2.75,
        "C+": 2.5,
        "C": 2.0,
        "D": 1.0
    }
    return bobot.get(label.upper(), 0)


def hitung_total_sks(sks):
    return sum(sks)


def hitung_total_nilai(bobot, sks):
    total = 0
    for i in range(len(bobot)):
        total += bobot[i] * sks[i]
    return total


def hitung_ips(total_nilai, total_sks):
    if total_sks == 0:
        return 0
    return round(total_nilai / total_sks, 2)