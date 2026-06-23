from blue import mhitung, result

ar = [1, 5, 3, 2, 4, 900, 78, 90, 44, 78]
ar.sort()
print(ar)

find = int(input("Masukkan angka: "))

# Panggil mhitung dan tangkap hasil dan langkah-langkah mid
hasil, steps = mhitung(ar, find)

# Tampilkan langkah-langkah mid
for mid in steps:
    print(f"Mid saat ini: {mid}")

# Tampilkan hasil akhir
print(hasil)
