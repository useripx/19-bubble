def searchbin(ar, find):
    l=0
    h=len(ar)-1
    mid=int((l+h)/2)
    hasil="tidak ada hasil"

    while (l<=h):
        if ar[mid] == find:
            hasil = f"ditemukan pada index {mid}"
            break
        elif ar[mid] > find:
            l = mid-1
            mid = int((l+h)/2)
        elif ar[mid] < find:
            h = mid+1
            mid = int((l+h)/2)

    return hasil
def result():
    pass