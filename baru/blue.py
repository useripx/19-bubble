nama =  "Nama: Yogi Ario Pratama", "NPM: 2313020004", "Kelas: 1J", "Materi: Binary Search"
for i in nama:
    print(i)
print("\n")

def mhitung(ar, find):
    f = 0
    k = len(ar) - 1
    hasil = "Tidak ditemukan"
    steps = []  # Untuk menyimpan langkah-langkah mid

    while f <= k:
        mid = int((f + k) / 2)
        steps.append(mid)  # Menyimpan mid di setiap iterasi
        if ar[mid] == find:
            hasil = f"Ditemukan pada index {mid}"
            return hasil, steps
        elif ar[mid] > find:
            k = mid - 1
        elif ar[mid] < find:
            f = mid + 1

    return hasil, steps

def result():
    pass
