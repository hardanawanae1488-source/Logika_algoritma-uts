import fungsi

print("=== PROGRAM BANGUN DATAR ===")
print("1. Persegi")
print("2. Persegi Panjang")
print("3. Segitiga")
print("4. Lingkaran")
print("5. Jajar Genjang")
print("6. Trapesium")
print("7. Belah Ketupat")
print("8. Layang-layang")
print("9. Elips")
print("10. Segi Enam Beraturan")

pilih = int(input("Pilih bangun datar (1-10): "))

if pilih == 1:
    s = float(input("Sisi: "))
    print("Luas =", fungsi.luas_persegi(s))
    print("Keliling =", fungsi.keliling_persegi(s))

elif pilih == 2:
    p = float(input("Panjang: "))
    l = float(input("Lebar: "))
    print("Luas =", fungsi.luas_persegi_panjang(p, l))
    print("Keliling =", fungsi.keliling_persegi_panjang(p, l))

elif pilih == 3:
    a = float(input("Alas: "))
    t = float(input("Tinggi: "))
    b = float(input("Sisi b: "))
    c = float(input("Sisi c: "))
    print("Luas =", fungsi.luas_segitiga(a, t))
    print("Keliling =", fungsi.keliling_segitiga(a, b, c))

elif pilih == 4:
    r = float(input("Jari-jari: "))
    print("Luas =", fungsi.luas_lingkaran(r))
    print("Keliling =", fungsi.keliling_lingkaran(r))

elif pilih == 5:
    a = float(input("Alas: "))
    t = float(input("Tinggi: "))
    b = float(input("Sisi miring: "))
    print("Luas =", fungsi.luas_jajar_genjang(a, t))
    print("Keliling =", fungsi.keliling_jajar_genjang(a, b))

elif pilih == 6:
    a = float(input("Sisi sejajar a: "))
    b = float(input("Sisi sejajar b: "))
    t = float(input("Tinggi: "))
    c = float(input("Sisi c: "))
    d = float(input("Sisi d: "))
    print("Luas =", fungsi.luas_trapesium(a, b, t))
    print("Keliling =", fungsi.keliling_trapesium(a, b, c, d))

elif pilih == 7:
    d1 = float(input("Diagonal 1: "))
    d2 = float(input("Diagonal 2: "))
    s = float(input("Sisi: "))
    print("Luas =", fungsi.luas_belah_ketupat(d1, d2))
    print("Keliling =", fungsi.keliling_belah_ketupat(s))

elif pilih == 8:
    d1 = float(input("Diagonal 1: "))
    d2 = float(input("Diagonal 2: "))
    a = float(input("Sisi a: "))
    b = float(input("Sisi b: "))
    print("Luas =", fungsi.luas_layang_layang(d1, d2))
    print("Keliling =", fungsi.keliling_layang_layang(a, b))

elif pilih == 9:
    a = float(input("Sumbu a: "))
    b = float(input("Sumbu b: "))
    print("Luas =", fungsi.luas_elips(a, b))

elif pilih == 10:
    s = float(input("Sisi: "))
    print("Luas =", fungsi.luas_segi_enam(s))
    print("Keliling =", fungsi.keliling_segi_enam(s))

else:
    print("Pilihan tidak valid")