# main.py
import os
from utils import *

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def menu():
    print("---------- menu ----------")
    print("1. konversi nilai ke label")
    print("2. konversi label ke bobot")
    print("3. hitung total sks yang diambil")
    print("4. hitung total nilai")
    print("5. hitung IPS")
    print("6. exit")

clear()

while True:
    menu()
    pilihan = input("Pilihan: ")

    # ===== LATIHAN 1 =====
    if pilihan == "1":
        print("\n--- Konversi Nilai ke Label ---")
        nilai = int(input("Masukkan nilai: "))
        print("Label:", nilai_ke_label(nilai))
        input("\nTekan ENTER untuk kembali ke menu...")
        clear()

    # ===== LATIHAN 2 =====
    elif pilihan == "2":
        print("\n--- Konversi Label ke Bobot ---")
        label = input("Masukkan label: ")
        print("Bobot:", label_ke_bobot(label))
        input("\nTekan ENTER untuk kembali ke menu...")
        clear()

    # ===== LATIHAN 3 =====
    elif pilihan == "3":
        print("\n--- Hitung Total SKS ---")
        jumlah = int(input("Jumlah Data: "))
        sks = []

        for i in range(jumlah):
            sks.append(int(input(f"SKS {i+1}: ")))

        print("Total SKS:", hitung_total_sks(sks))
        input("\nTekan ENTER untuk kembali ke menu...")
        clear()

    # ===== LATIHAN 4 =====
    elif pilihan == "4":
        print("\n--- Hitung Total Nilai ---")
        jumlah = int(input("Jumlah Data: "))
        sks = []
        bobot = []

        for i in range(jumlah):
            sks.append(int(input(f"SKS {i+1}: ")))

        for i in range(jumlah):
            nilai = int(input(f"Nilai {i+1}: "))
            bobot.append(label_ke_bobot(nilai_ke_label(nilai)))

        print("Total Nilai:", hitung_total_nilai(bobot, sks))
        input("\nTekan ENTER untuk kembali ke menu...")
        clear()

    # ===== LATIHAN 5 =====
    elif pilihan == "5":
        print("\n--- Hitung IPS ---")
        jumlah = int(input("Jumlah Data: "))
        sks = []
        bobot = []

        for i in range(jumlah):
            sks.append(int(input(f"SKS {i+1}: ")))

        for i in range(jumlah):
            nilai = int(input(f"Nilai {i+1}: "))
            bobot.append(label_ke_bobot(nilai_ke_label(nilai)))

        total_sks = hitung_total_sks(sks)
        total_nilai = hitung_total_nilai(bobot, sks)

        print("IPS:", hitung_ips(total_nilai, total_sks))
        input("\nTekan ENTER untuk kembali ke menu...")
        clear()

    # ===== EXIT =====
    elif pilihan == "6":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")
        input("Tekan ENTER...")
        clear()