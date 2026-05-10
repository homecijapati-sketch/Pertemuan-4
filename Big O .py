# ==================================================
# PRAKTIKUM: ANALISIS KOMPLEKSITAS ALGORITMA
# ==================================================

# --------------------------
# LATIHAN 1: Kompleksitas O(n)
# --------------------------
def latihan1(n):
    jumlah = 0
    for i in range(n):  # Loop tunggal, berjalan n kali
        jumlah += 1
    return jumlah

# --------------------------
# LATIHAN 2: Kompleksitas O(n) (Dua Loop Berurutan)
# --------------------------
def latihan2(n):
    jumlah = 0
    for i in range(n):  # Loop pertama n kali
        jumlah += 1
    for j in range(n):  # Loop kedua n kali
        jumlah += 1
    return jumlah

# --------------------------
# LATIHAN 3: Kompleksitas O(n²) (Loop Bersarang)
# --------------------------
def latihan3(n):
    jumlah = 0
    for i in range(n):       # Loop luar n kali
        for j in range(n):    # Loop dalam berjalan n kali SETIAP i
            jumlah += 1
    return jumlah

# ==================================================
# PROGRAM UTAMA / PENGUJIAN
# ==================================================
if __name__ == "__main__":
    nilai_n = [5, 10, 20]  # Sesuai permintaan tugas

    print("=== HASIL PERHITUNGAN ITERASI ===")
    print("n | Latihan 1 (O(n)) | Latihan 2 (O(n)) | Latihan 3 (O(n²))")
    print("-"*60)

    for n in nilai_n:
        l1 = latihan1(n)
        l2 = latihan2(n)
        l3 = latihan3(n)
        print(f"{n} | {l1:>15} | {l2:>15} | {l3:>15}")
        