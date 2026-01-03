import math

# 1. Kubus
def volume_kubus(s):
    return s ** 3

def luas_permukaan_kubus(s):
    return 6 * s * s

# 2. Balok
def volume_balok(p, l, t):
    return p * l * t

def luas_permukaan_balok(p, l, t):
    return 2 * (p*l + p*t + l*t)

# 3. Bola
def volume_bola(r):
    return (4/3) * math.pi * r**3

def luas_permukaan_bola(r):
    return 4 * math.pi * r**2

# 4. Tabung
def volume_tabung(r, t):
    return math.pi * r**2 * t

def luas_permukaan_tabung(r, t):
    return 2 * math.pi * r * (r + t)

# 5. Kerucut
def volume_kerucut(r, t):
    return (1/3) * math.pi * r**2 * t

def luas_permukaan_kerucut(r, s):
    return math.pi * r * (r + s)

# 6. Prisma Segitiga
def volume_prisma_segitiga(luas_alas, t):
    return luas_alas * t

def luas_permukaan_prisma_segitiga(ka, kb, kc, t):
    return (ka + kb + kc) * t

# 7. Limas Segi Empat
def volume_limas_segiempat(luas_alas, t):
    return (1/3) * luas_alas * t

# 8. Limas Segitiga
def volume_limas_segitiga(luas_alas, t):
    return (1/3) * luas_alas * t

# 9. Prisma Segi Empat
def volume_prisma_segiempat(p, l, t):
    return p * l * t

# 10. Kerucut Terpancung
def volume_kerucut_terpancung(r1, r2, t):
    return (1/3) * math.pi * t * (r1**2 + r1*r2 + r2**2)