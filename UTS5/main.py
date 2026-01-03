import fungsi

print("=== PROGRAM BANGUN RUANG ===")
print("1. Kubus")
print("2. Balok")
print("3. Bola")
print("4. Tabung")
print("5. Kerucut")
print("6. Prisma Segitiga")
print("7. Limas Segi Empat")
print("8. Limas Segitiga")
print("9. Prisma Segi Empat")
print("10. Kerucut Terpancung")

pilih = int(input("Pilih bangun ruang (1-10): "))

if pilih == 1:
    s = float(input("Sisi: "))
    print("Volume =", fungsi.volume_kubus(s))
    print("Luas Permukaan =", fungsi.luas_permukaan_kubus(s))

elif pilih == 2:
    p = float(input("Panjang: "))
    l = float(input("Lebar: "))
    t = float(input("Tinggi: "))
    print("Volume =", fungsi.volume_balok(p, l, t))
    print("Luas Permukaan =", fungsi.luas_permukaan_balok(p, l, t))

elif pilih == 3:
    r = float(input("Jari-jari: "))
    print("Volume =", fungsi.volume_bola(r))
    print("Luas Permukaan =", fungsi.luas_permukaan_bola(r))

elif pilih == 4:
    r = float(input("Jari-jari: "))
    t = float(input("Tinggi: "))
    print("Volume =", fungsi.volume_tabung(r, t))
    print("Luas Permukaan =", fungsi.luas_permukaan_tabung(r, t))

elif pilih == 5:
    r = float(input("Jari-jari: "))
    t = float(input("Tinggi: "))
    s = float(input("Garis pelukis: "))
    print("Volume =", fungsi.volume_kerucut(r, t))
    print("Luas Permukaan =", fungsi.luas_permukaan_kerucut(r, s))

elif pilih == 6:
    luas_alas = float(input("Luas alas: "))
    t = float(input("Tinggi prisma: "))
    print("Volume =", fungsi.volume_prisma_segitiga(luas_alas, t))

elif pilih == 7:
    luas_alas = float(input("Luas alas: "))
    t = float(input("Tinggi limas: "))
    print("Volume =", fungsi.volume_limas_segiempat(luas_alas, t))

elif pilih == 8:
    luas_alas = float(input("Luas alas: "))
    t = float(input("Tinggi limas: "))
    print("Volume =", fungsi.volume_limas_segitiga(luas_alas, t))

elif pilih == 9:
    p = float(input("Panjang: "))
    l = float(input("Lebar: "))
    t = float(input("Tinggi: "))
    print("Volume =", fungsi.volume_prisma_segiempat(p, l, t))

elif pilih == 10:
    r1 = float(input("Jari-jari atas: "))
    r2 = float(input("Jari-jari bawah: "))
    t = float(input("Tinggi: "))
    print("Volume =", fungsi.volume_kerucut_terpancung(r1, r2, t))

else:
    print("Pilihan tidak valid")