import math

# 1. Persegi
def luas_persegi(s):
    return s * s

def keliling_persegi(s):
    return 4 * s

# 2. Persegi Panjang
def luas_persegi_panjang(p, l):
    return p * l

def keliling_persegi_panjang(p, l):
    return 2 * (p + l)

# 3. Segitiga
def luas_segitiga(a, t):
    return 0.5 * a * t

def keliling_segitiga(a, b, c):
    return a + b + c

# 4. Lingkaran
def luas_lingkaran(r):
    return math.pi * r * r

def keliling_lingkaran(r):
    return 2 * math.pi * r

# 5. Jajar Genjang
def luas_jajar_genjang(a, t):
    return a * t

def keliling_jajar_genjang(a, b):
    return 2 * (a + b)

# 6. Trapesium
def luas_trapesium(a, b, t):
    return 0.5 * (a + b) * t

def keliling_trapesium(a, b, c, d):
    return a + b + c + d

# 7. Belah Ketupat
def luas_belah_ketupat(d1, d2):
    return 0.5 * d1 * d2

def keliling_belah_ketupat(s):
    return 4 * s

# 8. Layang-layang
def luas_layang_layang(d1, d2):
    return 0.5 * d1 * d2

def keliling_layang_layang(a, b):
    return 2 * (a + b)

# 9. Elips
def luas_elips(a, b):
    return math.pi * a * b

# 10. Segi Enam Beraturan
def luas_segi_enam(s):
    return (3 * math.sqrt(3) / 2) * s * s

def keliling_segi_enam(s):
    return 6 * s